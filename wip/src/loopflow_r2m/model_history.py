# -*- coding: utf-8 -*-
"""RMModels 換檔前，把舊的 R2M.ifc 留在同一層。log 只對照已留下的檔。"""
from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

Row = Tuple[str, str]
_STAMP = "%y%m%d_%H%M%S"


class ModelKeepError(Exception):
    """舊檔沒留下，或換檔失敗後舊檔仍在備份名。"""


def format_export_stamp(when: datetime) -> str:
    """本機時間：260829_200105。"""
    return when.strftime(_STAMP)


def stamp_from_last_export(timestamp_text: str) -> Optional[str]:
    """config.json 的 UTC 時間改成同一個底線格式。"""
    text = str(timestamp_text or "").strip()
    if not text:
        return None
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is not None:
        parsed = parsed.astimezone()
    return format_export_stamp(parsed)


def parse_models_log(text: str) -> List[Row]:
    rows: List[Row] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            continue
        rows.append((parts[0], parts[1]))
    return rows


def stamp_of_current(rows: Sequence[Row], canonical_name: str) -> Optional[str]:
    for stamp, name in reversed(list(rows)):
        if name == canonical_name:
            return stamp
    return None


def allocate_backup(folder: Path, canonical: Path, stamp: str) -> Path:
    """R2M_260829_200105.ifc；同名已在就加 _2、_3。"""
    plain = folder / "{}_{}{}".format(canonical.stem, stamp, canonical.suffix)
    if not plain.exists():
        return plain
    for number in range(2, 1000):
        candidate = folder / "{}_{}_{}{}".format(
            canonical.stem, stamp, number, canonical.suffix
        )
        if not candidate.exists():
            return candidate
    raise ModelKeepError("Could not allocate a backup filename")


def _read_rows(log_path: Path) -> List[Row]:
    if not log_path.is_file():
        return []
    return parse_models_log(log_path.read_text(encoding="utf-8"))


def _write_rows(log_path: Path, rows: Sequence[Row]) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join("{}  {}\n".format(stamp, name) for stamp, name in rows)
    with open(log_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def resolve_previous_stamp(final: Path, history_log: Optional[Path], last_export_timestamp) -> str:
    """對照裡的正式檔時間，否則 last_export，否則檔案修改時間。"""
    if history_log is not None:
        found = stamp_of_current(_read_rows(Path(history_log)), final.name)
        if found:
            return found
    from_config = stamp_from_last_export(last_export_timestamp)
    if from_config:
        return from_config
    return format_export_stamp(datetime.fromtimestamp(final.stat().st_mtime))


def _restore(backup: Path, final: Path) -> bool:
    try:
        os.replace(str(backup), str(final))
    except OSError:
        return False
    return final.is_file() and not backup.exists()


def replace_keeping_previous(
    pending_path,
    final_path,
    *,
    history_log=None,
    now=None,
    last_export_timestamp=None,
    replace_fn=None,
):
    """
    正式檔已在時先改名留下，再換上 pending。

    改名沒成功就不換新檔、也不改對照。換檔失敗就把舊檔改回原名。
    history_log 省略時仍留檔，只是不寫對照（給舊的測試呼叫）。
    """
    from .publish import atomic_replace

    pending = Path(pending_path)
    final = Path(final_path)
    log_path = Path(history_log) if history_log is not None else None
    when = now if now is not None else datetime.now()
    new_stamp = format_export_stamp(when)
    backup = None
    previous_stamp = ""

    if final.is_file():
        previous_stamp = resolve_previous_stamp(final, log_path, last_export_timestamp)
        try:
            backup = allocate_backup(final.parent, final, previous_stamp)
            os.replace(str(final), str(backup))
        except ModelKeepError:
            raise
        except OSError as exc:
            raise ModelKeepError("Could not keep the old model: {}".format(exc)) from exc
        if not backup.is_file() or final.exists():
            raise ModelKeepError("Old model was not kept: {}".format(backup))

    replace = replace_fn or atomic_replace
    try:
        replace(pending, final)
    except Exception as exc:
        if backup is not None and backup.is_file():
            if not _restore(backup, final):
                raise ModelKeepError(
                    "Publish failed: {}. Old model remains at {}".format(exc, backup)
                ) from exc
        raise ModelKeepError("Publish failed: {}".format(exc)) from exc

    if not final.is_file():
        raise ModelKeepError("Published file is missing: {}".format(final))
    if backup is not None and not backup.is_file():
        raise ModelKeepError("Old model is missing after publish: {}".format(backup))

    if log_path is not None:
        rows = _read_rows(log_path)
        if backup is not None:
            rewritten = False
            for index in range(len(rows) - 1, -1, -1):
                if rows[index][1] == final.name:
                    rows[index] = (rows[index][0], backup.name)
                    rewritten = True
                    break
            if not rewritten:
                rows.append((previous_stamp, backup.name))
        rows.append((new_stamp, final.name))
        _write_rows(log_path, rows)
    return backup
