# -*- coding: utf-8 -*-
"""RMModels 換檔前把舊的 R2M.ifc 留在同一層。"""
from __future__ import annotations

import os
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from tests import SRC  # noqa: F401

from loopflow_r2m.model_history import (
    ModelKeepError,
    format_export_stamp,
    replace_keeping_previous,
    stamp_from_last_export,
)
from loopflow_r2m.names import MODELS_LOG_NAME


def _copy(pending: Path, final: Path):
    final.parent.mkdir(parents=True, exist_ok=True)
    final.write_bytes(Path(pending).read_bytes())


class ModelHistoryTests(unittest.TestCase):
    def test_first_export_has_no_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            final = root / "models" / "R2M.ifc"
            pending = root / "models" / "R2M.pending.ifc"
            pending.parent.mkdir()
            pending.write_bytes(b"new")
            log = root / MODELS_LOG_NAME
            backup = replace_keeping_previous(
                pending,
                final,
                history_log=log,
                now=datetime(2026, 8, 29, 20, 1, 5),
                replace_fn=_copy,
            )
            self.assertIsNone(backup)
            self.assertEqual(final.read_bytes(), b"new")
            self.assertEqual(list(final.parent.glob("R2M_*.ifc")), [])
            self.assertEqual(log.read_text(encoding="utf-8"), "260829_200105  R2M.ifc\n")

    def test_second_export_keeps_old_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "models"
            folder.mkdir()
            final = folder / "R2M.ifc"
            final.write_bytes(b"old")
            log = root / MODELS_LOG_NAME
            log.write_text("260829_200105  R2M.ifc\n", encoding="utf-8")
            pending = folder / "R2M.pending.ifc"
            pending.write_bytes(b"new")
            backup = replace_keeping_previous(
                pending,
                final,
                history_log=log,
                now=datetime(2026, 8, 30, 9, 11, 22),
                replace_fn=_copy,
            )
            kept = folder / "R2M_260829_200105.ifc"
            self.assertEqual(backup, kept)
            self.assertEqual(kept.read_bytes(), b"old")
            self.assertEqual(final.read_bytes(), b"new")
            self.assertEqual(
                log.read_text(encoding="utf-8"),
                "260829_200105  R2M_260829_200105.ifc\n260830_091122  R2M.ifc\n",
            )

    def test_missing_log_uses_last_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "models"
            folder.mkdir()
            final = folder / "R2M.ifc"
            final.write_bytes(b"legacy")
            file_time = datetime(2020, 1, 1, 0, 0, 0)
            os.utime(final, (file_time.timestamp(), file_time.timestamp()))
            raw = "2026-08-29T12:01:05+00:00"
            expected = stamp_from_last_export(raw)
            self.assertNotEqual(expected, format_export_stamp(file_time))
            pending = folder / "R2M.pending.ifc"
            pending.write_bytes(b"new")
            log = root / MODELS_LOG_NAME
            backup = replace_keeping_previous(
                pending,
                final,
                history_log=log,
                now=datetime(2026, 8, 30, 9, 11, 22),
                last_export_timestamp=raw,
                replace_fn=_copy,
            )
            kept = folder / "R2M_{}.ifc".format(expected)
            self.assertEqual(backup, kept)
            self.assertEqual(kept.read_bytes(), b"legacy")
            self.assertIn(kept.name, log.read_text(encoding="utf-8"))

    def test_name_collision_adds_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "models"
            folder.mkdir()
            (folder / "R2M_260829_200105.ifc").write_bytes(b"earlier")
            final = folder / "R2M.ifc"
            final.write_bytes(b"old")
            log = root / MODELS_LOG_NAME
            log.write_text("260829_200105  R2M.ifc\n", encoding="utf-8")
            pending = folder / "R2M.pending.ifc"
            pending.write_bytes(b"new")
            backup = replace_keeping_previous(
                pending,
                final,
                history_log=log,
                now=datetime(2026, 8, 30, 9, 11, 22),
                replace_fn=_copy,
            )
            self.assertEqual(backup.name, "R2M_260829_200105_2.ifc")
            self.assertEqual((folder / "R2M_260829_200105.ifc").read_bytes(), b"earlier")
            self.assertEqual(backup.read_bytes(), b"old")

    def test_failed_replace_restores_old_file_and_skips_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "models"
            folder.mkdir()
            final = folder / "R2M.ifc"
            final.write_bytes(b"old")
            log = root / MODELS_LOG_NAME
            log.write_text("260829_200105  R2M.ifc\n", encoding="utf-8")
            pending = folder / "R2M.pending.ifc"
            pending.write_bytes(b"new")

            def locked(_pending, _final):
                raise OSError("locked")

            with self.assertRaises(ModelKeepError):
                replace_keeping_previous(
                    pending,
                    final,
                    history_log=log,
                    now=datetime(2026, 8, 30, 9, 11, 22),
                    replace_fn=locked,
                )
            self.assertEqual(final.read_bytes(), b"old")
            self.assertEqual(pending.read_bytes(), b"new")
            self.assertFalse((folder / "R2M_260829_200105.ifc").exists())
            self.assertEqual(log.read_text(encoding="utf-8"), "260829_200105  R2M.ifc\n")


if __name__ == "__main__":
    unittest.main()
