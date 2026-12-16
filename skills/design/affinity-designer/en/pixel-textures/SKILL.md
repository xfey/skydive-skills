---
name: affinity-designer-pixel-textures
title: "Pixel brush textures inside vector shapes"
description: "Paint on a separate raster layer while a live vector outline limits the texture."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Vector boundary", "Pixel layer", "Clipped texture", "Paint Brush Tool"]
sources:
  - title: "Affinity Designer 2 · Layer clipping"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/layerClip.html"
  - title: "Affinity Designer 2 · Painting pixel brush strokes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Painting/pixel_painting.html"
  - title: "Affinity Designer 2 · Paint Brush Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_paintBrush.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Pixel brush textures inside vector shapes

Paint on a separate raster layer while a live vector outline limits the texture.

1. Switch to **Pixel Persona**. Create a pixel layer with **⌘⇧N** (**Ctrl+Shift+N**). In **Layers**, drag its row onto the vector shape’s name. Select the indented pixel child.

2. Use **Paint Brush Tool (B)** and choose a texture in **Brushes**. **Width** sets the footprint in pixels. Reduce **Flow** for gradual buildup and lower **Hardness** for softer edges.

![Pixel brush textures inside vector shapes · Vector boundary · Pixel layer · Clipped texture](./assets/controls.svg)

3. Leave **Protect Alpha** off while adding pixels to a blank layer. Enable it to repaint only existing marks. Change the child’s opacity and blend mode independently of the parent fill.

4. Return to **Designer Persona > Node Tool (A)** and reshape the parent to reveal or hide the texture. To move the texture within that fixed outline, select only the pixel child and drag with **V**.
