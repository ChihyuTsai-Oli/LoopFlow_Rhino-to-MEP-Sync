[繁體中文版](./README_zh-TW.md)

An open-source workflow automation tool developed by **蔡智聿 (Chihyu Tsai)**. [https://intro.chihyu-tsai.com](https://intro.chihyu-tsai.com)

---

# LoopFlow｜Rhino to MEP Sync

Rhino publishes an architectural-shell IFC for Revit and Archicad. BIM sends geometry back as IFC, which Rhino attaches as a Worksession reference. **Design stays in Rhino.** Exchange is IFC only. There is no LoopFlow plug-in on the BIM side.

Rhino installs as a single `.yak`.

For the concept and use cases, see the [ATLAS introduction](https://chihyu-tsai.com/loopflow/r2m/).

## Features

- **Storey registration** — Draw a closed horizontal curve on each floor by hand, then register its name and FL (structural floor elevation)
- **Architectural shell** — Write the selected layers to one IFC, hung on those frames (length unit: centimetres)
- **Height correction** — Align geometry returned from BIM with the Rhino model height
- **Pipe / wall reference** — Bring BIM geometry back into Rhino as a Worksession reference for comparison
- **Open / Health** — Config folder and last successful publish time

No camera, lights, or live link. Do not use inbound geometry for drawings or as a Tag source.

Full notes: [documentation](./docs/README.md).

## Quick start

Install **loopflow Rhino to MEP Sync** through `PackageManager` in Rhino 8 or 9, then restart Rhino. Use the **LoopFlow R2M** toolbar; the BIM side uses the built-in IFC tools in Archicad or Revit.

[Overview](./docs/USER_GUIDE.md) · [Commands](./docs/COMMANDS.md)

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

- [LoopFlow｜Semi-automated Design](https://github.com/ChihyuTsai-Oli/LoopFlow)
- [LoopFlow｜Rhino to Blender Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Blender-Sync)
- [LoopFlow｜Rhino to Octane Sync](https://github.com/ChihyuTsai-Oli/LoopFlow_Rhino-to-Octane-Sync)
- [LoopFlow｜R2X Toolbar](https://github.com/ChihyuTsai-Oli/LoopFlow_R2X)

## License and credits

MIT. See [LICENSE](./LICENSE). Icon credits: [CREDITS](./CREDITS.md).
