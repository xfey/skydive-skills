---
name: sketchup-section-slice
title: "Section Fill, slice edges and CAD projection"
description: "Resolve open cut loops and choose between a live display, generated edges and a section file."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Section Fill", "Create Group from Slice", "Section Slice", "DWG"]
sources:
  - title: "SketchUp · Creating and Using Section Planes"
    url: "https://help.sketchup.com/en/sketchup/slicing-model-peer-inside"
  - title: "SketchUp · Customizing Modeling Settings to Complement a Style"
    url: "https://help.sketchup.com/en/sketchup/customizing-modeling-settings-complement-style"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/en/sketchup/creating-and-editing-style"
---

# Section Fill, slice edges and CAD projection

**Styles → Edit → Modeling Settings → Section Fill** fills closed section loops. Click the fill swatch to change the color and adjust **Section Cut Width** for the boundary weight.

- Loops must close within the same group or component hierarchy. Edges in adjacent groups may appear to touch on screen yet fail to enclose a fillable region.

- Right-click the plane → **Troubleshoot Section Fill**. Inspect the red circles at incomplete boundaries. Close holes in the source faces, then update the style for reuse.

![Gap  ·  fill fails · Closed section  ·  void remains](./assets/controls.svg)

- **Create Group from Slice** generates a group of intersection edges at the current plane. Find it in **Outliner** and move it clear. Later plane movements leave the generated edges in place.

- For a separate drawing, select the plane → **File → Export → Section Slice**. Pick DWG or DXF and open **Options** for drawing scale and line settings.

- **True Section (Orthographic)** looks straight at the slice. **Screen Projection** follows the camera, so an oblique view foreshortens the exported outlines.
