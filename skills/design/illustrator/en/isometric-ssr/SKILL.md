---
name: illustrator-isometric-ssr
title: "Project three isometric faces with scale, shear and rotate"
description: "Project flat artwork onto a 30° isometric grid with exact scale and signed angles for each face."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [isometric, SSR, Scale, Shear, Rotate]
sources:
  - title: "Scale objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/scale-objects.html"
  - title: "Shear objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/shear-objects.html"
  - title: "Align graphic objects with guides"
    url: "https://helpx.adobe.com/illustrator/desktop/measure-and-align/grids-and-guides/align-graphic-objects-with-guides.html"
  - title: "How to Create Advanced Isometric Illustrations Using the SSR Method | Envato Tuts+"
    url: "https://design.tutsplus.com/tutorials/how-to-create-advanced-isometric-illustrations-using-the-ssr-method--vector-1058"
---

# Project three isometric faces with scale, shear and rotate

Start with three separate 100 px squares. Group each face with its details. Always project from a fresh flat drawing.

1. For each face choose `Object > Transform > Scale`, set **Non-Uniform**, **Horizontal 100%**, **Vertical 86.6025%**. This factor is **cos 30° = √3/2**.
2. For the top choose `Object > Transform > Shear`, **Horizontal** axis, **+30°**. Double-click **Rotate (R)** and enter **−30°**. Its bounding box is about **173.205 × 100 px**.

![Project the top in three operations · Vertical scale 100 × cos 30° · Shear +30° then rotate −30°](./assets/setup.svg)

3. For the left face use horizontal shear **−30°**, then rotate **−30°**. For the right face shear **+30°**, then rotate **+30°**. Both outer edges should be vertical.
4. Enable `View > Smart Guides` with **Cmd+U** (Windows **Ctrl+U**). Drag by an anchor to snap corresponding corners to the lower two edges of the diamond.
5. For a grid, **Option**-drag (Windows **Alt**-drag) the diamond by one edge length along a slope. Repeat with **Cmd+D** (Windows **Ctrl+D**). Duplicate the row along the other slope, then choose `View > Guides > Make Guides`.

![Face angles in shear / rotate order · Left −30° / −30° · Right +30° / +30° · Snap the three shared vertices](./assets/result.svg)
