---
name: inkscape-paint-order
title: "Paint order for fill, stroke and markers"
description: "Change which components cover one another inside one object."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Paint order", "Fill", "Stroke", "Markers"]
sources:
  - title: "Inkscape · Guide · Ordering Markers, Stroke and Fill"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ordering-markers-stroke-and-fill.html"
  - title: "Inkscape · 1.4.2 source · stroke-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/stroke-style.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Paint order for fill, stroke and markers

Change which components cover one another inside one object.

1. Open **Object → Fill and Stroke → Stroke style**. Find **Order** and read each sequence from first painted to last painted.

2. The default fills first, strokes next and paints markers last. A centered stroke therefore covers the interior by half its width.

![Paint order for fill, stroke and markers · Stroke on top · Fill on top · Markers last](./assets/controls.svg)

3. Paint stroke before opaque fill to conceal the inside half. A 6 px stroke then shows roughly 3 px outside a straight boundary.

4. Place markers earlier to let the stroke cover their attachment points. This sequence does not change object stacking or the geometric path.
