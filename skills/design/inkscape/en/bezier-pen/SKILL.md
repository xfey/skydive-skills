---
name: inkscape-bezier-pen
title: "Bézier tangents and pen constraints"
description: "Alternate straight and curved segments and control the outgoing tangent."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pen Tool", "Bézier", "Tangents", "Orthogonal lines"]
sources:
  - title: "Inkscape · Guide · The Pen Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pen-tool.html"
  - title: "Inkscape · 1.4.2 source · pen-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/pen-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Bézier tangents and pen constraints

Alternate straight and curved segments and control the outgoing tangent.

1. Choose **Pen (B)** in regular Bézier mode. Click for corners or drag at a node to pull out tangent handles. Longer handles draw more of the curve toward the tangent.

2. Hold **Control** (**Ctrl**) to constrain segment or handle angles. During a handle drag press **Shift** to move only the outgoing handle.

![Bézier tangents and pen constraints · Click for lines · Drag tangents · Orthogonal](./assets/controls.svg)

3. **Backspace** removes the last point in progress. **Enter** ends an open path. Click the initial anchor to close, or an endpoint of a selected open path to continue it.

4. Choose straight-segment mode to ignore accidental drags. The orthogonal mode alternates perpendicular directions, with **Shift** switching the next direction.
