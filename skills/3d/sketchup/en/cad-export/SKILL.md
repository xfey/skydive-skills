---
name: sketchup-cad-export
title: "2D Graphic or 3D Model export"
description: "Send a view at drawing scale, a mesh with selected entity classes or a transparent raster."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["2D Graphic", "3D Model", "DWG", "DXF", "PNG"]
sources:
  - title: "SketchUp · Importing and Exporting CAD Files"
    url: "https://help.sketchup.com/en/sketchup/importing-and-exporting-cad-files"
  - title: "SketchUp · Importing and Exporting Image Files"
    url: "https://help.sketchup.com/en/sketchup/importing-and-exporting-image-files"
  - title: "SketchUp · Viewing a Model"
    url: "https://help.sketchup.com/en/sketchup/viewing-model"
---

# 2D Graphic or 3D Model export

For a plan or elevation, set **Camera → Parallel Projection** and a matching **Standard View**. **File → Export → 2D Graphic → DWG/DXF** converts the current projection to linework.

- In **Options → Drawing Scale & Size** choose **Full Scale** for 1:1 CAD geometry. For 1:50, one output unit represents 50 model units of the same kind. Choose the receiving AutoCAD version.

- Under **Profile Lines**, **None** uses standard width. **Polylines with Width** preserves heavier outlines. Separate profiles onto a layer for independent drafting control.

![2D Graphic  ·  elevation · 3D Model  ·  spatial mesh](./assets/controls.svg)

- **File → Export → 3D Model → DWG/DXF → Options** keeps spatial geometry. Include faces, edges, construction geometry, dimensions, text or materials according to the receiving application.

- Where offered, **Flat-faceted (Polyface)** keeps facets for polygon editing. **Smooth (SubD)** targets subdivision workflows and needs a compatible newer CAD version.

- For raster output choose **2D Graphic → PNG → Options**, clear **Use View Size** and set pixel dimensions. **Transparent Background** removes the backdrop. **Line Scale Multiplier** adjusts apparent edge weight.
