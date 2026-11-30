[繁體中文版](./README_zh-TW.md)

An open-source workflow automation tool developed by **蔡智聿 (Chihyu Tsai)**. [https://intro.chihyu-tsai.com](https://intro.chihyu-tsai.com)

---

# LoopFlow｜Rhino to MEP Sync

Rhino publishes an architectural-shell IFC for Revit and Archicad. BIM sends geometry back as IFC, which Rhino attaches as a Worksession reference. **Design stays in Rhino.** Exchange is IFC only. There is no LoopFlow plug-in on the BIM side.

Rhino installs as a single `.yak`.

## Features

- **Storey registration** — Draw a closed horizontal curve on each floor by hand, then register its name and FL (structural floor elevation)
- **Architectural shell** — Write the selected layers to one IFC, hung on those frames (length unit: centimetres)
- **Height correction** — Heights in BIM follow FL. `RMInbound` shifts inbound geometry back onto the Rhino model’s Z, so it does not sit at the building-elevation numbers
- **Pipe / wall reference** — BIM IFC becomes unlocked meshes. Save by hand, then attach as a Worksession to overlay against the model
- **Open / Health** — Config folder and last successful publish time

No camera, lights, or live link. Do not use inbound geometry for drawings or as a Tag source.

Full notes: [documentation](./docs/README.md).

## Quick start

### Installation

1. Open Rhino 8 or Rhino 9 and run `PackageManager`.
2. Search for **`loopflow Rhino to MEP Sync`** and install.
3. Or download `loopflow-rhino-to-mep-sync-1.1.3-rh8_0-win.yak` from [Releases](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/releases) and install from file.
4. **Quit Rhino completely and reopen it.**
5. Use the **LoopFlow R2M** toolbar. Hover names are **R2M Open**, **R2M Storey**, **R2M Models**, and **R2M Inbound**. If it does not appear: **Tools → Options → Plug-ins**, enable **LoopFlow R2M**. If it still does not show, type `RMOpen` once.

Commands: `RMOpen`, `RMStorey`, `RMModels`, `RMInbound`. Save the `.3dm` first (Inbound may use a blank new file). The folder that holds the `.3dm` is the work folder. Settings and IFC live next to it in `_LoopFlow_Config/loopflow_R2M/`.

## Basic workflow

A whole-building file and a partial-storey file in the same folder share one `config.json`. To inbound against the partial file, run `RMModels` on that file first so the correction value matches it.

1. Draw storey frames and run `RMStorey`.
2. Run `RMModels` to write `models/R2M.ifc`. The previous file stays as `R2M_YYMMDD_HHMMSS.ifc`. Rename that stamped file if a whole-building copy and a partial copy both need to stay.
3. Archicad: **File → Open** the IFC as a new file. Revit: **Link IFC**, then create matching Levels and Floor Plans.
4. Draw 3D geometry (walls are fine for a test), export **IFC4** with the built-in exporter, selected objects only, no extra coordinate offset.
5. In a blank Rhino file, run `RMInbound` (pick the working file’s `config.json`), save by hand, then attach that `.3dm` as a Worksession. Inbound height should match the Rhino model.

Step-by-step: [overview](./docs/USER_GUIDE.md) and [commands](./docs/COMMANDS.md).

## System requirements

- **Rhino 8 and Rhino 9** (Windows). Both use the same package.
- **Archicad** or **Revit** (3D BIM is required)

Exchange is **IFC only**. Archicad: File → Open as a new file (do not Merge). Revit: Link IFC, then create Levels at the frame elevations and open Floor Plans.

Dialogs are in English; Traditional Chinese is the source of truth for this guide.

## Support

- [Discussions](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/discussions): ask questions and share your experience
- [Issues](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-MEP-Sync/issues): report bugs or suggest improvements
- [Changelog](./CHANGELOG.md): review released changes

LoopFlow is a solo project by an architect and interior designer. AI assists with code and documentation; workflow, design decisions, and production checks stay with the author.

Response times vary with project workload.

## Related projects

- [LoopFlow｜Half-automatic 2D/3D Sync](https://github.com/ChihyuTsai-Oli/LoopFlow)
- [LoopFlow｜Rhino to Blender Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Blender-Sync)
- [LoopFlow｜Rhino to Octane Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Octane-Sync)
- [LoopFlow｜R2X Toolbar](https://github.com/ChihyuTsai-Oli/LoopFlow_R2X)

## License and credits

MIT. See [LICENSE](./LICENSE). Icon credits: [CREDITS](./CREDITS.md).
