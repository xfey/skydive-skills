---
name: inkscape-stroke-joins
title: "Stroke caps, joins and miter limits"
description: "Control endpoint extension and corner projection independently of stroke width."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Stroke style", "Cap", "Join", "Miter limit"]
sources:
  - title: "Inkscape · Guide · Strokes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/strokes.html"
  - title: "Inkscape · 1.4.2 source · stroke-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/stroke-style.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Stroke caps, joins and miter limits

Control endpoint extension and corner projection independently of stroke width.

1. Open **Object → Fill and Stroke → Stroke style** (**⇧⌘F**, **Ctrl+Shift+F**). Set a width and unit after assigning stroke paint.

2. A butt cap ends at the node. Round and square caps extend about half a stroke width beyond each open end.

![Stroke caps, joins and miter limits · Cap extension · Round join · Miter join](./assets/controls.svg)

3. Choose a round join for a curved exterior, bevel for a flat cutoff or miter to extend both edges until they meet.

4. The miter ratio at angle θ is **1 / sin(θ/2)**. When it exceeds the limit, a standard miter falls back to a bevel. Raise the limit to preserve sharper tips.
