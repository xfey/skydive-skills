---
name: photoshop-radial-repeat-transform
title: "Free Transform with an offset reference point and repeated copies"
description: "Set a rotation center, calculate the angle for evenly spaced copies and distinguish repeat from repeat with copy."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Free Transform, repeat transform, radial pattern, reference point]
sources:
  - title: "Duplicate and transform objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/duplicate-objects-as-you-transform.html"
  - title: "Move reference point for transformations in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/move-reference-point-for-transformations.html"
  - title: "Draw shapes in Adobe Express | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/draw-shapes-paths/create-shapes/create-shapes.html"
---

# Free Transform with an offset reference point and repeated copies

For **N** evenly spaced positions including the original, rotate each copy by **360° / N**. With 24 positions the step is **15°**.

1. Keep the source on its own layer. Press **Cmd+R** (Windows **Ctrl+R**) and drag two perpendicular guides from the rulers to mark the pivot. Its distance from the source sets the radius.
2. With the layer selected and no path points active, press **Option+Cmd+T** (Windows **Alt+Ctrl+T**) to transform a copy. Enable **Toggle Reference Point** in the options bar.
3. Drag the reference point to the intersection. Enter the calculated angle, leaving width and height at **100%**. Commit with **Return** (Windows **Enter**).

![Rotation center · Offset pivot, First copy · 15°, 24 marks](./assets/diagram.svg)

4. Press **Shift+Option+Cmd+T** (Windows **Shift+Alt+Ctrl+T**) **N − 2** more times. Each press repeats the rotation on a new copy. One extra repeat overlaps the original.
5. `Edit > Transform > Again` (**Shift+Cmd+T** (Windows **Shift+Ctrl+T**)) repeats without copying. If the copies spiral, check for a scale change in the first transform.

![Repeat counts · 12 marks, 24 marks, 36 marks](./assets/settings.svg)
