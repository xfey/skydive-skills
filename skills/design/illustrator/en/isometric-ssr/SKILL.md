---
name: illustrator-isometric-ssr
title: "Isometric projection: Scale, Shear and Rotate angles by plane"
description: "Scale, Shear and Rotate (SSR) project flat paths onto three isometric planes using one vertical scale and signed angle pairs."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [isometric projection, SSR, Scale, Shear, Rotate]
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

# Isometric projection: Scale, Shear and Rotate angles by plane

Apply the three transforms in order to separate copies. These commands change path coordinates, so retain a flat source for revisions.

1. **Scale all planes.** Choose `Object > Transform > Scale`. Select **Non-Uniform**, set horizontal to **100%** and vertical to **86.6025%** (cos 30° = √3/2).
2. **Top plane.** In `Object > Transform > Shear`, use the **Horizontal** axis and **+30°**. Double-click **Rotate (R)** and enter **−30°**. A 100 px square becomes a rhombus about 173.205 × 100 px.

![Project the top in three operations · Vertical scale 100 × cos 30° · Shear +30° then rotate −30°](./assets/setup.svg)

3. **Side planes.** Starting from scaled copies, shear then rotate **−30° / −30°** for the left plane and **+30° / +30°** for the right. Both outer edges remain vertical.
4. **Join planes.** Enable `View > Smart Guides` (**Cmd+U**, Windows **Ctrl+U**). Drag by a corner anchor to snap corresponding vertices to the lower edges of the top plane.
5. **Repeat a grid.** **Option**-drag (Windows **Alt**-drag) a tile by one edge vector. Repeat with **Cmd+D** (Windows **Ctrl+D**), then duplicate the row along the other edge. Choose `View > Guides > Make Guides`.

![Face angles in shear / rotate order · Left −30° / −30° · Right +30° / +30° · Snap the three shared vertices](./assets/result.svg)
