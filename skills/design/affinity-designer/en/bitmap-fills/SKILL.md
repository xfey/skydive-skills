---
name: affinity-designer-bitmap-fills
title: "Bitmap tiling, extension and scale"
description: "Position a texture once and decide how tiles and object resizing affect it."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Zero", "Wrap", "Mirror", "Bitmap", "Scale with object"]
sources:
  - title: "Affinity Designer 2 · Gradient Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_gradient.html"
  - title: "Affinity Designer 2 · Gradient and bitmap fills"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/gradientEditor.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Bitmap tiling, extension and scale

Position a texture once and decide how tiles and object resizing affect it.

1. Select the shape and choose **Gradient Tool (G) > Context > Fill > Type > Bitmap**. Load an image and choose **Extend > Zero** to position a single copy with the central node.

2. Drag the end handles to resize along each axis. Enable **Maintain fill aspect ratio** to couple the axes. **Rotate gradient** rotates the bitmap in 90° steps.

![Bitmap tiling, extension and scale · Zero · Wrap · Mirror](./assets/controls.svg)

3. Choose **Wrap** for repeated tiles, **Mirror** for alternating reflected edges or **Repeat** for a continuous repeating pattern. Reduce the handle span to fit more tiles in the same boundary.

4. **Scale with object** changes texture size with the shape. Clear it for a fixed texture scale. Under **Quality**, **Nearest** preserves hard pixel steps while **Bilinear** or **Lanczos3** interpolates.
