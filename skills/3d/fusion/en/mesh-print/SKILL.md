---
name: fusion-mesh-print
title: "Save As Mesh, tessellation and slicer handoff"
description: "Choose STL or 3MF, refine curved surfaces and send geometry to a local print utility."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Save As Mesh", "STL", "3MF", "3D Print"]
sources:
  - title: "Autodesk Fusion · Save bodies in a component as 3MF, OBJ, or STL files"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-SAVE-AS-MESH.htm"
  - title: "Autodesk Fusion · 3D print a design"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-3D-PRINT.htm"
---

# Save As Mesh, tessellation and slicer handoff

Right-click a body or component in the **Design** Browser → **Save As Mesh**. **Structure** combines bodies into **One File** or creates **One Body Per File**.

- **3MF** carries units. **STL** stores unitless triangles. Match **Unit Type** to the slicer import convention. Binary STL is smaller than ASCII for the same facets.

- In **Utilities → Make → 3D Print**, use **Export** and enable **Preview**. Expand **Refinement Settings**. A smaller **Surface Deviation** reduces the maximum gap from the original surface.

![Facets approximating an arc](./assets/controls.svg)

- **Normal Deviation** limits angular variation. **Maximum Edge Length** also subdivides flatter regions. Tighter settings increase triangle count and file size.

- For direct handoff set **Preparation Type → Print Utility**. Choose the installed slicer under **Application** or locate it with **Custom**, select format and confirm.
