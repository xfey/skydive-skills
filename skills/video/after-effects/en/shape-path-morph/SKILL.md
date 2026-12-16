---
name: after-effects-shape-path-morph
title: "Shape path interpolation and Bézier vertex matching"
description: "Control morphs by matching vertex order, path direction and the first vertex of closed paths."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["shape morph", "Bézier path", "first vertex", "interpolation"]
sources:
  - title: "Managing and animating shape paths and masks"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
  - title: "Paint and path operations, Shape attributes for shape layers"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# Shape path interpolation and Bézier vertex matching

Shape interpolation pairs vertices by order. Keeping the same number of points and matching their direction avoids twisting between keyframes.

1. In **Contents**, **Control-click** (Windows **right-click**) a parametric shape path and choose **Convert To Bezier Path**. A path drawn with **Pen Tool (G)** already has editable vertices.

2. On closed paths select corresponding vertices with **Selection Tool (V)**. Choose `Layer > Mask and Shape Path > Set First Vertex` on each. A larger square identifies the first point.

![Four corresponding vertices · Circle · Midpoint · Diamond](./assets/diagram.svg)

3. Enable the **Path** stopwatch. At another time drag vertices and direction handles, or copy a second path’s **Path** value and paste it into the animated property.

4. Under the Pen, use **Convert Vertex Tool** to click a smooth point and retract its handles. Drag from a corner to extend handles. Select multiple vertices with **Shift-click** to move them together.

5. Scrub the midpoint for crossings. Correct mismatched first vertices or winding direction on the source paths before pasting again. Press **U** and use **F9** on the Path keys to ease the interpolation.
