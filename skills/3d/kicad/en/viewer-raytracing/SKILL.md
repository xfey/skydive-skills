---
name: kicad-viewer-raytracing
title: "Raytracing, model visibility and image export"
description: "Render a saved view with physical shading and control which components appear."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["3D Viewer", "Raytracing", "3D Models", "DNP", "PNG"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Generating images with the 3D Viewer"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#generating_images_with_the_3d_viewer"
  - title: "KiCad 9.0 · PCB Editor · 3D viewer controls"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#3d_viewer_controls"
  - title: "KiCad 9.0 · PCB Editor · Appearance Manager"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#appearance_manager"
---

# Raytracing, model visibility and image export

Open **View → 3D Viewer** from the PCB Editor. Frame the board in the interactive renderer before enabling **Preferences → Raytracing**.

- **Appearance** controls model categories including DNP. Check the footprint model path when only one body is missing, or the category switch when an entire class disappears.

- **Color swatches** change mask and board appearance. Save a preset to recall the same layer and model visibility later.

![Layer visibility · Raytracing · Image export](./assets/controls.svg)

- **Raytracing** computes lighting and shadows more slowly than interactive viewing. Grid lines and selection highlights disappear in this mode.

- **File → Export Current View as PNG** saves the current image. JPG and clipboard copy are also available. Use the PCB Editor’s STEP exporter for solid geometry.
