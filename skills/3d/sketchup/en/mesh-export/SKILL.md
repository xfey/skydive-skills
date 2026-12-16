---
name: sketchup-mesh-export
title: "GLB, USDZ, OBJ and STL export"
description: "Choose a delivery format by material support, packaging, mesh orientation and unit handling."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["glTF", "GLB", "USDZ", "OBJ", "STL"]
sources:
  - title: "SketchUp · Working with GLTF Files"
    url: "https://help.sketchup.com/en/sketchup/working-gltf-files"
  - title: "SketchUp · Working with USD Files"
    url: "https://help.sketchup.com/en/sketchup/working-usdz-files"
  - title: "SketchUp · Exporting OBJ Files"
    url: "https://help.sketchup.com/en/sketchup/exporting-obj-files"
  - title: "SketchUp · Importing and Exporting STL Files for 3D Printing"
    url: "https://help.sketchup.com/en/sketchup/importing-and-exporting-stl-files-3d-printing"
---

# GLB, USDZ, OBJ and STL export

**File → Export → 3D Model** lists the installed exporters. Pick the format before opening **Options**. Select the desired objects first if the exporter supports selection-only output.

- **GLTF Binary File (`.glb`)** packages glTF geometry and supported material maps into one binary asset. Use a photoreal face style to inspect roughness and normal maps before export.

- Choose **USDZ** for a packaged USD scene. Where offered, **Feature Level → Round Trip** favors reimport to SketchUp. **Texture Level → Baked** trades larger textures for mapping fidelity.

![GLB  ·  single package · OBJ  ·  linked files](./assets/controls.svg)

- For **OBJ**, deliver the `.obj`, matching `.mtl` and exported texture files together. Enable **Triangulate All Faces** when the receiver needs triangles and **Swap YZ Coordinates** for Y-up software.

- **Export Two-Sided Faces** duplicates polygons to preserve front/back appearance. For a closed mesh, orient normals outward first to avoid requiring doubled faces.

- **STL** transfers triangles without material assignments or a reliable unit declaration. Match **STL Units** to the slicer, use **Binary** for a compact file and export a closed solid.
