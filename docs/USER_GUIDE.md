# LoopFlow R2M overview

R2M sends an architectural shell from Rhino to Archicad or Revit, then brings BIM geometry back as a Rhino Worksession reference. Make design changes in Rhino. See the [homepage](../README.md) for installation and the [command guide](./COMMANDS.md) for controls.

1. Draw one horizontal, closed frame for each storey in Rhino. Use `RMStorey` to register its name and **FL structural level**.
2. Save the .3dm, then use `RMModels` to publish selected layers as an architectural IFC.
3. Receive the IFC in BIM: **open it as a new file** in Archicad, or **Link IFC** in Revit and create matching Levels and Floor Plans.
4. Create the needed 3D reference geometry in BIM. Export selected objects as **IFC4** without an extra coordinate offset.
5. Run `RMInbound` in an empty Rhino file. Select the BIM IFC and the original project's settings. Save a .3dm yourself and attach it to the working file as a Worksession reference.

Use the reference for coordination and snapping, not as a drawing or Tag source. If a project contains whole-building and partial-storey exports, run `RMModels` for the partial set before importing its IFC so the height correction matches.

---

[Documentation index](./README.md) · Overview · [Commands](./COMMANDS.md)
