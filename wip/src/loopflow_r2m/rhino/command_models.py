"""RMModels：建築殼 IFC 發布鏈。"""

from __future__ import annotations

from datetime import datetime, timezone
from os.path import basename

from loopflow_r2m.config import (
    ConfigError,
    default_config,
    has_saved_panel,
    load_config,
    panel_for,
    save_config,
    set_panel,
)
from loopflow_r2m.exceptions import R2MStop
from loopflow_r2m.guid import compress_guid
from loopflow_r2m.ifc_validate import ValidateError
from loopflow_r2m.ifc_write import ExportMeta, ExportProduct, ExportStorey
from loopflow_r2m.layers import layer_is_excluded
from loopflow_r2m.logutil import append_log
from loopflow_r2m.model_history import ModelKeepError
from loopflow_r2m.names import PRODUCT_VERSION, DEFAULT_IFC_TYPE, ELEVATION_SHIFT_KEY
from loopflow_r2m.paths import config_paths
from loopflow_r2m.publish import publish_models
from loopflow_r2m.rhino.collect import collect_objects, default_geom_enabled, layer_rows
from loopflow_r2m.rhino.dialogs import confirm_yes, show_models_dialog
from loopflow_r2m.rhino.meshutil import geometry_to_mesh, mesh_to_ifc, meshing_parameters
from loopflow_r2m.rhino.storeys import read_storeys
from loopflow_r2m.storey import (
    STATUS_BELOW,
    STATUS_OK,
    XY_INSIDE,
    XY_OUTSIDE,
    XY_TOUCH,
    StoreyPlanError,
    assign_storey,
    classify_bbox_xy,
    elevation_shift,
)
from loopflow_r2m.units import rhino_to_ifc


COMMAND = "RMModels"


def _persist_panel(paths, config, document_name, choice, log_msg):
    """寫這個 3dm 的面板。占用時警告，不擋發布。"""
    set_panel(config, document_name, choice)
    try:
        save_config(paths["config"], config)
        append_log(paths["log"], "INFO", COMMAND, log_msg)
        return True
    except ConfigError as exc:
        append_log(paths["log"], "WARN", COMMAND, str(exc))
        _print("Could not write config.json: %s" % exc)
        return False


class _Restore(object):
    def __init__(self, doc):
        self.doc = doc
        self.modified = bool(doc.Modified)
        # IsSelected 是方法不是屬性；漏括號會恆為真，等於把全文件記成已選取。
        self.selected = [obj.Id for obj in doc.Objects if obj.IsSelected(False) > 0]
        self.hidden = []
        self.locked = []

    def reveal(self, obj):
        if obj.IsHidden:
            self.hidden.append(obj.Id)
            self.doc.Objects.Show(obj.Id, True)
        if obj.IsLocked:
            self.locked.append(obj.Id)
            self.doc.Objects.Unlock(obj.Id, True)

    def restore(self):
        for oid in self.hidden:
            self.doc.Objects.Hide(oid, True)
        for oid in self.locked:
            self.doc.Objects.Lock(oid, True)
        self.doc.Objects.UnselectAll()
        for oid in self.selected:
            self.doc.Objects.Select(oid)
        self.doc.Modified = self.modified


def _print(message):
    import Rhino

    Rhino.RhinoApp.WriteLine(message)


def run_rmmodels(doc):
    """回傳結果 dict。取消或擋住時帶 ok=False。"""
    restore = _Restore(doc)
    ctx = {"paths": None}
    try:
        return _run(doc, restore, ctx)
    except R2MStop as exc:
        paths = ctx["paths"]
        if paths:
            append_log(paths["log"], "ERROR", COMMAND, exc.english_message)
        _print("RMModels stopped: " + exc.english_message)
        return {"ok": False, "reason": exc.english_message}
    except ValidateError as exc:
        paths = ctx["paths"]
        if paths:
            append_log(paths["log"], "ERROR", COMMAND, str(exc))
        _print("RMModels validation failed: " + str(exc))
        return {"ok": False, "reason": str(exc)}
    except ModelKeepError as exc:
        paths = ctx["paths"]
        if paths:
            append_log(paths["log"], "ERROR", COMMAND, str(exc))
        _print("RMModels publish failed: " + str(exc))
        return {"ok": False, "reason": str(exc)}
    except ConfigError as exc:
        _print("RMModels config error: " + str(exc))
        return {"ok": False, "reason": str(exc)}
    finally:
        restore.restore()


def _run(doc, restore, ctx):
    import Rhino

    path = doc.Path
    if not path:
        raise R2MStop("Save the document before publishing.")
    paths = config_paths(path)
    ctx["paths"] = paths
    paths["root"].mkdir(parents=True, exist_ok=True)
    paths["models"].mkdir(parents=True, exist_ok=True)
    append_log(paths["log"], "INFO", COMMAND, "start")

    document_name = basename(path)
    if paths["config"].is_file():
        config = load_config(paths["config"])
    else:
        config = default_config(document_name, PRODUCT_VERSION)

    storeys = read_storeys(doc)
    try:
        shift = elevation_shift(storeys)
    except StoreyPlanError as exc:
        raise R2MStop(str(exc)) from exc
    _print("Elevation shift (FL minus frame Z): %s" % shift)
    lines = [
        "%s  FL=%s  (frame Z=%s)" % (item.name, item.fl, item.frame_z)
        for item in sorted(storeys, key=lambda row: row.frame_z)
    ]
    lines.append("Top storey has no upper bound.")
    lines.append(
        "Only objects strictly inside a storey frame are published. "
        "Touching a frame stops the command."
    )
    _print("Storeys:")
    for line in lines:
        _print("  " + line)

    dialog_saved = panel_for(config, document_name)

    def on_save(choice_):
        if not _persist_panel(paths, config, document_name, choice_, "panel saved"):
            raise ConfigError("config.json 無法寫入（檔案可能被占用）")

    def on_load():
        if paths["config"].is_file():
            try:
                fresh = load_config(paths["config"])
            except ConfigError:
                return None
            if not has_saved_panel(fresh, document_name):
                return None
            return panel_for(fresh, document_name)
        if not has_saved_panel(config, document_name):
            return None
        return panel_for(config, document_name)

    choice = show_models_dialog(
        lines, layer_rows(doc, ""), dialog_saved, on_save, on_load
    )
    if choice is None:
        raise R2MStop("Cancelled.")

    _persist_panel(
        paths, config, document_name, choice, "panel written before publish"
    )

    exclude_token = choice["exclude_token"]
    selected = [
        path_
        for path_ in choice["layer_paths"]
        if not layer_is_excluded(path_, exclude_token)
    ]
    if not selected:
        raise R2MStop("No layers left after exclude token.")
    types = dict(choice["layer_type_map"])
    for path_ in selected:
        if path_ not in types:
            types[path_] = DEFAULT_IFC_TYPE

    counts = {row["path"]: row["count"] for row in layer_rows(doc, "")}
    _print(
        "Each listed layer becomes one IFC type. "
        "Default type is IfcPlate. Ceilings: IfcCovering."
    )
    for path_ in selected:
        _print("  %s (%s) → %s" % (path_, counts.get(path_, 0), types[path_]))
    if not confirm_yes("Publish with this type map?", COMMAND):
        raise R2MStop("Cancelled.")

    geom_enabled = default_geom_enabled(choice["geom"])
    density = choice["mesh_density"]
    objects, skipped_block = collect_objects(doc, selected, geom_enabled)
    for obj in objects:
        restore.reveal(obj)

    scale_to_m = Rhino.RhinoMath.UnitScale(
        doc.ModelUnitSystem, Rhino.UnitSystem.Meters
    )
    scale_to_cm = Rhino.RhinoMath.UnitScale(
        doc.ModelUnitSystem, Rhino.UnitSystem.Centimeters
    )
    mp = meshing_parameters(density, scale_to_m)
    products = []
    problems = []
    per_storey = {}
    highest_z = None
    skipped_outside = 0
    skipped_below = 0
    frames = {item.name: item for item in storeys}
    for obj in objects:
        mesh = geometry_to_mesh(obj.Geometry, mp)
        if mesh is None:
            problems.append("%s: no mesh" % obj.Id)
            continue
        bbox = mesh.GetBoundingBox(True)
        hit = assign_storey(bbox.Min.Z, storeys)
        if hit.status == STATUS_BELOW:
            skipped_below += 1
            continue
        if hit.status != STATUS_OK:
            problems.append("%s: storey %s" % (obj.Id, hit.status))
            continue
        frame = frames[hit.name]
        relation = classify_bbox_xy(
            (bbox.Min.X, bbox.Min.Y, bbox.Max.X, bbox.Max.Y),
            frame.polygon,
        )
        if relation == XY_OUTSIDE:
            skipped_outside += 1
            continue
        if relation == XY_TOUCH:
            problems.append("%s: touches storey frame %s" % (obj.Id, hit.name))
            continue
        if relation != XY_INSIDE:
            problems.append("%s: storey frame %s" % (obj.Id, relation))
            continue
        per_storey[hit.name] = per_storey.get(hit.name, 0) + 1
        if highest_z is None or bbox.Max.Z > highest_z:
            highest_z = bbox.Max.Z
        layer = doc.Layers[obj.Attributes.LayerIndex]
        vertices, faces = mesh_to_ifc(mesh, scale_to_cm)
        products.append(
            ExportProduct(
                ifc_type=types[layer.FullPath],
                global_id=compress_guid(str(obj.Id).replace("-", "")),
                name=str(obj.Id),
                storey_name=hit.name,
                vertices=vertices,
                faces=faces,
            )
        )
    _print("Skipped outside storey frames: %s" % skipped_outside)
    _print("Skipped below lowest storey: %s" % skipped_below)
    if problems:
        raise R2MStop("Cannot publish: " + "; ".join(problems[:8]))
    if not products:
        raise R2MStop(
            "No meshable objects strictly inside a storey frame. "
            "Skipped below lowest storey: %s; skipped outside frames: %s."
            % (skipped_below, skipped_outside)
        )

    # 最高層無上界，所以改用這份摘要讓使用者看出有沒有物件飄到天上。
    _print("Objects per storey:")
    for item in sorted(storeys, key=lambda row: row.frame_z):
        _print("  %s  %s" % (item.name, per_storey.get(item.name, 0)))
    _print("Highest object Z: %s" % highest_z)
    append_log(paths["log"], "INFO", COMMAND, "highest object Z %s" % highest_z)
    proxy_count = sum(
        1 for item in products if item.ifc_type == "IfcBuildingElementProxy"
    )
    if products and proxy_count * 2 >= len(products):
        warn = (
            "Warning: %s of %s objects are IfcBuildingElementProxy. "
            "Archicad may hide them. Set Wall/Slab/Covering on those layers."
            % (proxy_count, len(products))
        )
        _print(warn)
        append_log(paths["log"], "WARN", COMMAND, warn)
    append_log(
        paths["log"],
        "INFO",
        COMMAND,
        "skipped outside storey frames %s" % skipped_outside,
    )
    append_log(
        paths["log"],
        "INFO",
        COMMAND,
        "skipped below lowest storey %s" % skipped_below,
    )

    export_storeys = [
        ExportStorey(
            item.name,
            rhino_to_ifc(item.fl, scale_to_cm),
            rhino_to_ifc(item.frame_z, scale_to_cm),
        )
        for item in storeys
    ]
    meta = ExportMeta(
        filename=paths["ifc"].name,
        project_name=config.get("project_name") or paths["ifc"].stem,
        site_name=config.get("site_name") or config.get("project_name") or "Site",
        building_name=config.get("building_name") or config.get("project_name") or "Building",
        product_version=PRODUCT_VERSION,
    )
    last_export = config.get("last_export") if isinstance(config.get("last_export"), dict) else {}
    report = publish_models(
        paths["pending"],
        paths["ifc"],
        meta,
        export_storeys,
        products,
        history_log=paths["models_log"],
        last_export_timestamp=last_export.get("timestamp"),
    )

    config["product_version"] = PRODUCT_VERSION
    persist_choice = dict(choice)
    persist_choice["exclude_token"] = exclude_token
    persist_choice["layer_paths"] = selected
    persist_choice["layer_type_map"] = types
    persist_choice["geom"] = geom_enabled
    persist_choice["mesh_density"] = density
    set_panel(config, document_name, persist_choice)
    config[ELEVATION_SHIFT_KEY] = shift
    config["last_export"] = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "ifc_path": "models/" + paths["ifc"].name,
        "object_count": len(products),
        "storey_count": len(storeys),
    }
    save_config(paths["config"], config)
    msg = "published %s objects, %s storeys, elevation_shift %s" % (
        len(products),
        len(storeys),
        shift,
    )
    if skipped_block:
        msg += "; skipped %s blocks" % skipped_block
    if skipped_outside:
        msg += "; skipped %s outside frames" % skipped_outside
    if skipped_below:
        msg += "; skipped %s below lowest storey" % skipped_below
    if report.get("kept"):
        msg += "; kept %s" % report["kept"]
    append_log(paths["log"], "INFO", COMMAND, msg)
    _print("RMModels: " + msg)
    report["ok"] = True
    report["path"] = str(paths["ifc"])
    report["skipped_block"] = skipped_block
    report["skipped_outside"] = skipped_outside
    return report
