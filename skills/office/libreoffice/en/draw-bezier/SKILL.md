---
name: libreoffice-draw-bezier
title: "Bézier points and tangent handles"
description: "Convert primitives to curves and edit individual segments."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Bézier", "Edit Points", "Handles"]
sources:
  - title: "Editing Curves"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/line_edit.html"
  - title: "Edit Points"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05270000.html"
  - title: "To Curve"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/13050100.html"
---

# Bézier points and tangent handles

Select a shape and use `Shape > Convert > To Curve`. Conversion replaces its original parametric controls with editable points.

1. Press `F8` to edit points. Drag a square point to move a segment endpoint or a round handle to change curvature.

2. A corner permits independent tangent directions. A smooth point keeps handles collinear. Symmetric handles also match lengths.

![Corner · Smooth · Symmetric](./assets/draw-bezier.svg)

3. Use the point toolbar to insert a point on a segment or convert a straight segment to a curve. Deleting a point reconnects its neighbors.

4. Close a path to join its first and last points. Leave point mode before resizing the entire shape.
