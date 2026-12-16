---
name: inkscape-deep-selection
title: "Deep selection and overlapping objects"
description: "Target a child, cycle through a stack or select objects crossed by a gesture."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Selector Tool", "Ctrl+Click", "Alt+Click", "Touch selection"]
sources:
  - title: "Inkscape · Guide · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 source · select-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/select-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Deep selection and overlapping objects

Target a child, cycle through a stack or select objects crossed by a gesture.

1. Use **Selector (S)**. **Control-click** (**Ctrl+click**) targets a child inside nested groups. Add **Shift** to toggle that child without losing other selections.

2. Repeat **⌥-click** (**Alt+click**) at one point to select successively lower objects. With the pointer still there, **⌥-scroll** (**Alt+scroll**) also cycles the stack. Some Linux window managers intercept Alt gestures.

![Deep selection and overlapping objects · Group child · Cycle below · Touch selection](./assets/controls.svg)

3. Drag from empty space to enclose whole objects. Hold **Shift** at the start to force a selection box over existing artwork.

4. With nothing selected, **⌥-drag** (**Alt+drag**) draws a touch selection across objects. With a selection, the same gesture moves it from anywhere.
