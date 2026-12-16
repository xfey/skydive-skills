---
name: capcut-pen-mask-window
title: "Custom Pen masks, inversion and feathering"
description: "Trace irregular boundaries, switch the visible side and refine an opening for background replacement."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Pen, custom mask, Invert, Feather, background replacement]
sources:
  - title: "How To Use The Pen Tool For Masking In CapCut (Easy Guide) · Ash's Tutorials"
    url: "https://www.youtube.com/watch?v=Z5kVm02qkFk"
  - title: "剪映电脑版 - 新增功能：钢笔蒙版 使用不规则形状的蒙版替换背景/调整素材中某一部分的颜色 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Y3XTNYm8STk"
  - title: "我如何用 3 个步骤掌握剪映专业版的「钢笔蒙版」功能？ · AI Toolbox"
    url: "https://www.youtube.com/watch?v=2O9ZZrMpYs8"
---

# Custom Pen masks, inversion and feathering

A closed mask separates the inside of the path from the outside. The layer below appears wherever the upper clip becomes transparent.

1. Place the source above the replacement layer. Open `Video > Mask > Pen` on the upper clip. Enlarge the player and click around the target contour, placing a vertex at each direction change.

2. Click the starting vertex to close the path. Use **Invert** to cut a hole instead of retaining the inside. A straight segment only needs its endpoints.

![Closed path, inverted opening and lower layer exposed](./assets/comparison.svg)

3. Drag vertices to refine the outline before increasing **Feather**. If a fringe remains, move the path slightly past the fringe and keep the soft transition narrow.

4. Position the replacement independently. To restore foreground details inside the opening, place a synchronized source copy above both layers and draw a second mask around only those details.

![Replacement confined to a custom mask](./assets/before-after.png)
