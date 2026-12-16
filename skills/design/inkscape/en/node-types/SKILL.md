---
name: inkscape-node-types
title: "Cusp, smooth, symmetric and auto-smooth nodes"
description: "Set tangent continuity and control how adjacent segments react to edits."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Node Tool", "Cusp", "Smooth", "Symmetric", "Auto-smooth"]
sources:
  - title: "Inkscape · Guide · About Node Types"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-types.html"
  - title: "Inkscape · 1.4.2 source · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Cusp, smooth, symmetric and auto-smooth nodes

Set tangent continuity and control how adjacent segments react to edits.

1. Select nodes with **Node Tool (N)**. **Shift+C** makes a cusp with independent handle directions. A cusp can still appear smooth when manually aligned.

2. **Shift+S** makes a smooth node. Its handles remain collinear but can have different lengths for unequal curvature on each side.

![Cusp, smooth, symmetric and auto-smooth nodes · Cusp · Smooth · Symmetric](./assets/controls.svg)

3. **Shift+Y** makes a symmetric node. Dragging one handle matches the opposite length as well as the tangent direction.

4. **Shift+A** makes an auto-smooth node. Move neighboring nodes to recalculate the tangent. Editing its handles directly gives up automatic fitting.
