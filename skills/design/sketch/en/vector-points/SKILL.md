---
name: sketch-vector-points
title: "Vector point types and corner radii"
description: "Control Bézier handle symmetry, split tangents and round individual straight points."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Mirrored", "Asymmetric", "Disconnected", "Bézier", "corner radius"]
sources:
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Vector point types and corner radii

Double-click a shape or press **Return**. In vector editing use **Tab** and **⇧Tab** to traverse points, **⇧**-click for multiple points and hold **⌥** to reveal handles.

- **1 · Straight** removes handles. Set **Inspector → Corners · Selected Point → Corner radius** per point or use **Toggle maximum corner radius**.

- **2 · Mirror angle and length** (Mirrored) keeps opposite handles equally long. Double-click a point to toggle between this and Straight.

![Four point modes with equal, independent or unequal handles](./assets/vector-points.svg)

- **3 · Independent** (Disconnected) frees both angles and lengths. **⌘**-drag a handle to disconnect it, or select its tip and press **Delete** to remove that handle.

- **4 · Mirror angle** (Asymmetric) preserves one tangent with unequal lengths. Hold **⇧** while dragging a tip to adjust length at a constant angle.

- **⇧**-click a segment to insert its midpoint. **⌘**-drag the segment itself to bend it and generate handles at both ends.
