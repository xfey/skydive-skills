---
name: affinity-photo-image-rasterize-trim
title: "Image layers, pixel layers and off-canvas trimming"
description: "Choose when to convert placed image data into editable pixels and when to discard overflow."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Pixel layer", "Image layer", "Image", "Rasterize", "Rasterize & Trim"]
sources:
  - title: "Affinity Photo 2 · Image layers"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerImage.html"
  - title: "Affinity Photo 2 · Rasterizing"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LayerOperations/rasterizing.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Image layers, pixel layers and off-canvas trimming

Choose when to convert placed image data into editable pixels and when to discard overflow.

1. **File > Place** inserts a raster file as an **Image** layer. Scale and rotate while it retains its source pixels. Opening a bitmap directly normally gives a **Pixel** layer.

2. Set the working size first. Duplicate with **⌘J** (**Ctrl+J**) to retain a separate original. Some brushes automatically rasterize an image before painting.

![Image layers, pixel layers and off-canvas trimming · Image · Rasterize · Rasterize & Trim](./assets/controls.svg)

3. Choose **Layer > Rasterize** for pixel editing. Multiple selected objects become separate pixel layers. **Preserve layer FX** keeps effects adjustable where offered.

4. Ordinary rasterization retains overflow. **Layer > Rasterize & Trim** cuts it off at the canvas, limiting what tools such as Inpainting can sample after a crop.
