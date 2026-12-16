---
name: sketchup-layout-rendering
title: "LayOut Raster, Vector and Hybrid rendering"
description: "Choose viewport line quality, texture support and display versus output resolution."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Raster", "Vector", "Hybrid", "Output Override"]
sources:
  - title: "LayOut · Rendering Models"
    url: "https://help.sketchup.com/en/layout/rendering-models"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/en/layout/document-setup"
  - title: "LayOut · Working with Dashes in SketchUp Files"
    url: "https://help.sketchup.com/en/layout/styling-sketchup-linework"
---

# LayOut Raster, Vector and Hybrid rendering

Select a model viewport → **SketchUp Model → Viewport** and choose the rendering mode. **Auto** renders changes as you work. With Auto off, click **Render** after a batch of edits.

- **Raster** renders faces, text and edges as pixels. Use it for sketchy lines, fog and Back Edges. Magnification beyond the raster resolution reveals pixels.

- **Vector** produces sharp scalable model lines and flat fills. Image textures and several screen effects disappear. Dense models can create large numbers of paths.

![Raster  ·  pixel steps · Hybrid  ·  vector silhouette](./assets/controls.svg)

- **Hybrid** combines vector edges with raster faces, textures and shadows. It can take longer to regenerate because both passes must finish.

- **Window → Document Setup → Rendering** separates **Display Resolution** for editing from **Output Resolution** for printing and export. Lower the former to improve interaction on dense sheets.

- **Output Override** can turn Raster viewports into Vector or Hybrid at export. Clear it when final output must retain raster-only styles. This setting can explain differences between canvas and PDF.
