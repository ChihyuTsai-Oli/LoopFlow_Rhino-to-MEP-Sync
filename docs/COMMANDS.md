# LoopFlow R2M Commands

[Overview](./USER_GUIDE.md) · [Installation](../README.md)

Use the Rhino command line or LoopFlow R2M toolbar. BIM applications use their built-in IFC tools; no LoopFlow plug-in is needed there.

| Command | Purpose and essential action |
|---|---|
| `RMOpen` | Open project settings, the IFC folder, and documentation. |
| `RMStorey` | Select one horizontal, closed frame per storey and register its name and **FL structural level**. Draw frames beyond the outer walls. Choose WholeBuilding for a complete building or PartialStoreys for selected floors; include frames touched by spanning objects. |
| `RMModels` | Save the .3dm, then select layers and IFC types to publish the architectural shell as `R2M.ifc`. Use `IfcCovering` for ceilings; the default type is `IfcPlate`. |
| `RMInbound` | In an empty Rhino file, import the BIM IFC4 and correct its height using the original project's settings. Save a .3dm yourself and attach it to the working file as a Worksession reference. |

**FL** is the structural level, not the finished floor level **FFL**. Draw each frame at the matching Rhino model height and enter its building level as FL.

## BIM exchange

| Application | Receive the shell | Return geometry |
|---|---|---|
| Archicad | Open `R2M.ifc` as a new file. | Export selected 3D objects as IFC4. |
| Revit | Link `R2M.ifc` and create matching Levels and Floor Plans. | Export selected 3D objects as IFC4. |

Do not add a coordinate offset on export. Use inbound geometry for coordination and snapping, not as a drawing or Tag source. Before importing a partial-storey IFC, run `RMModels` for that same partial set, then run `RMInbound`.

---

[LoopFlow R2M Navigation](./README.md) · [Overview](./USER_GUIDE.md) · Commands
