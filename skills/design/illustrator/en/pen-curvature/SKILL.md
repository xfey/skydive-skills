---
name: illustrator-pen-curvature
title: "Pen and Curvature tools: Bézier tangents and split handles"
description: "Pen sets explicit Bézier handles, while Curvature builds smooth segments from points and switches joins between smooth and corner."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Pen, Curvature, Bézier, anchors, handles]
sources:
  - title: "Draw curves with the Pen tool"
    url: "https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/draw-shapes/draw-curves-with-the-pen-tool.html"
  - title: "Draw shapes with the Curvature tool"
    url: "https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/draw-shapes/draw-shapes-with-the-curvature-tool.html"
  - title: "Convert anchor points on a path"
    url: "https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/modify-paths/convert-anchor-points-on-a-path.html"
---

# Pen and Curvature tools: Bézier tangents and split handles

Handle direction sets the tangent at the anchor. Length controls how far the segment follows that direction before turning.

1. **Place anchors.** With **Pen (P)** click for a corner or drag for a smooth point. Hold **Shift** to constrain the direction to 45° increments. Drag horizontally at the top or bottom of a curve.
2. **Control curvature.** Start with handles about a third of the span to the next anchor. Use **Direct Selection (A)** to move an anchor or lengthen a handle. Click the first anchor with **P** to close the path.

![Pen · tangent direction and closure · Horizontal tangent at an extremum · Click the first anchor to close](./assets/setup.svg)

3. **Split a tangent.** While drawing with **P**, hold **Option** (Windows **Alt**) and drag the outgoing handle independently. The incoming curve keeps its direction.
4. **Convert an existing join.** With **Anchor Point (Shift+C)** click a smooth point to retract both handles, drag from an anchor to create aligned handles, or drag one handle to break alignment.
5. **Let Curvature interpolate.** Press **Shift + grave accent** for **Curvature**. Click to place smooth points, double-click to place a corner or toggle an existing point, and press **Esc** to finish an open path.

![Handle direction at a join · Continuous tangent · Independent handle directions](./assets/result.svg)
