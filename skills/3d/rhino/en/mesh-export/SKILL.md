---
name: rhino-mesh-export
title: "STL and 3MF tessellation and OBJ attributes"
description: "Set mesh chord error and preserve the attributes needed by a printer or polygon editor."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Export", "Mesh", "STL", "3MF", "OBJ", "Tessellation"]
sources:
  - title: "McNeel · Rhino 8 · Mesh"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/mesh.htm"
  - title: "McNeel · Rhino 8 · Stereolithography (.stl) import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/stereolithography_stl_import_export.htm"
  - title: "McNeel · Rhino 8 · Windows Metafile (.3mf) export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/3mf.htm"
  - title: "McNeel · Rhino 8 · OBJ (.obj) file form import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/wavefront_obj_import_export.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/export.htm"
---

# STL and 3MF tessellation and OBJ attributes

Use **File → Export Selected** (`_Export`). For repeated exports generate a mesh first with **Mesh → From NURBS Object** (`_Mesh`) to reuse the same tessellation.

- In **Detailed Controls**, reduce **Maximum distance, edge to surface** to bound midpoint deviation. Reduce **Maximum angle** for finer sampling of changing normals. Smaller limits increase face count.

- Use **Preview** to inspect curved edges. Leave **Jagged seams** off for joined surfaces so mesh edges align. Existing meshes require editing or remeshing to add detail.

![STL and 3MF tessellation and OBJ attributes · Coarse / Refined / OBJ](./assets/controls.svg)

- **STL** writes triangles without a reliable unit declaration. Match slicer units and choose **Binary** for compact storage. Resolve open-object warnings before printing. **3MF** carries model units and supports a packaged print model.

- For **OBJ** choose **Polygon mesh objects**, export texture coordinates, vertex normals and material definitions. Use **Map Rhino Z to OBJ Y** for Y-up software. Send the MTL and image files with the OBJ.
