---
name: inkscape-live-boolean
title: "Boolean operation with linked operands"
description: "Maintain a live union, intersection or subtraction between editable paths."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Boolean operation", "BoolOps", "Operand path", "Swap operands"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-bool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Boolean operation with linked operands

Maintain a live union, intersection or subtraction between editable paths.

1. Copy the second path. On the receiving path add **Boolean operation** in **Path → Path Effects** and link the clipboard item as **Operand path**.

2. Choose union, intersection, difference or symmetric difference. Geometry from the linked path drives the result even when the operand is hidden.

![Boolean operation with linked operands · Linked operands · Intersection · Difference](./assets/controls.svg)

3. For subtraction, toggle **Swap operands** to reverse which area is removed. Stacking alone does not define the order in this effect.

4. Choose the input fill rules when nested subpaths yield unexpected holes. Edit the linked path to recalculate without rebuilding the operation.
