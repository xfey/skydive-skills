---
name: gimp-free-scissors
title: "Free Select and magnetic scissors"
description: "Mix freehand and polygonal outlines or snap segments to high-contrast edges."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Free Select", "Scissors Select", "Edge detection", "Polygon", "Selections"]
sources:
  - title: "GIMP 3.0 — Free Selection (Lasso)"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-free-select.html"
  - title: "GIMP 3.0 — Scissors Select"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-iscissors.html"
---

# Free Select and magnetic scissors

Free Select follows the pointer. Scissors estimate a boundary between successive control points.

`Tools > Selection Tools > Free Select` · **F**

1. Click for straight segments and drag for freehand sections within the same contour.
2. Use **Backspace** to undo the last segment. Click the starting point to close and press **Enter** to commit.
3. For visible contrast edges switch to `Tools > Selection Tools > Scissors Select` (**I**). Place anchors close together near sharp changes.

![Polygon · Edge snap · Extra anchors](./assets/diagram.svg)

4. Hold **Shift** while positioning a point to bypass automatic snapping. Click a poor segment to add a correction point.
5. Close at the first anchor, then click inside to convert the boundary to a selection. Use a path for a permanently editable outline.
