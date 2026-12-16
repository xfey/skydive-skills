---
name: powerpoint-edit-points
title: "Edit Points and Bézier handle constraints"
description: "Change the tangent and curvature on either side of a vertex without resizing the shape."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Edit Points, Freeform, Smooth Point, Straight Point, Corner Point]
sources:
  - title: "Draw a picture by combining and merging shapes | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/draw-a-picture-by-combining-and-merging-shapes"
  - title: "Types of Points (Vertexes) for Shapes in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/shapes/2016/types-of-points.html"
---

# Edit Points and Bézier handle constraints

Right-click a shape > **Edit Points**, or use `Shape Format > Edit Shape > Edit Points`. Drag a black square to move a vertex. Click it to reveal white control handles.

1. Right-click a segment to choose **Curved Segment** or **Straight Segment**. A curved segment leaves the vertex along the handle. Lengthening the handle increases its pull.

2. Right-click a vertex. **Smooth Point** mirrors both handles. **Straight Point** keeps them collinear with independent lengths. **Corner Point** frees both directions.

![Smooth Point (Mirrored) · Straight Point (Unequal lengths) · Corner Point (Independent)](./assets/edit-points.svg)

3. Use **Add Point** on a segment to localize a bend. **Delete Point** joins its neighbors with a new segment. Fewer points give longer uninterrupted curves.

4. **Open Path** breaks the outline at the selected vertex. **Close Path** reconnects the endpoints. A fill may still bridge an open outline visually.
