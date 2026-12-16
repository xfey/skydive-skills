---
name: libreoffice-draw-boolean-shapes
title: "Boolean Merge, Subtract and Intersect"
description: "Construct a single shape from overlapping areas and stacking order."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Merge", "Subtract", "Intersect"]
sources:
  - title: "Combining Objects and Constructing Shapes"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/combine_etc.html"
  - title: "Arrange"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05250000.html"
---

# Boolean Merge, Subtract and Intersect

Select overlapping 2D shapes in Draw. Use `Shape > Arrange` to place the intended base at the back before construction.

1. `Shape > Merge` retains the union of the occupied areas and eliminates internal overlap boundaries.

2. `Shape > Subtract` cuts the foreground shapes out of the backmost shape. Stacking order determines which area survives.

![Merge · Subtract · Intersect](./assets/draw-boolean-shapes.svg)

3. `Shape > Intersect` keeps only the region shared by the selected shapes. Nonoverlapping inputs have no common area.

4. The result takes the backmost object’s attributes. Keep source copies if later revisions require independent operands.
