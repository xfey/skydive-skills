---
name: photoshop-pen-tool-product-mask
title: "Pen tool paths, Bézier handles and compound vector masks"
description: "Combine closed paths, subtract holes and edit mask geometry without rasterizing the outline."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Pen tool, product cutout, vector mask, path operations]
sources:
  - title: "Draw paths with the Pen tool in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/draw-shapes-paths/draw-lines-curves/draw-paths-with-the-pen-tool.html"
  - title: "Mask layers with vector masks in Adobe Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/mask-layers-with-vector-masks.html"
  - title: "钢笔工具，用钢笔工具抠出大长腿实例 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/138056.html"
---

# Pen tool paths, Bézier handles and compound vector masks

**Path** creates geometry in the Paths panel. **Shape** creates a filled or stroked layer. Use a vector mask to apply a path directly to an existing layer.

1. Select **Pen (P)** in **Path** mode. Set **Path Operations > Combine Shapes**. Click corners and drag at the widest point of each bend, parallel to the edge.
2. At a sharp turn, **Option-drag** (Windows **Alt-drag**) the outgoing handle alone. Click the first anchor to close. Double-click **Work Path** in `Window > Paths` to name it.
3. With the saved path selected, choose **Subtract Front Shape** and close a second contour inside the first. **Intersect Shape Areas** keeps only the overlap.

![Compound path · Outer contour, Subtract opening, Vector mask](./assets/diagram.svg)

4. Select the target layer and the saved path, then choose `Layer > Vector Mask > Current Path`. **Path Selection (A)** moves an entire component.
5. Use **Direct Selection (A)** to edit individual anchors. Handle direction sets the tangent, length controls how far the curve follows it. **Properties > Feather** softens the mask without changing the path.

![Anchor controls · Smooth point, Corner, Direct Selection](./assets/settings.svg)
