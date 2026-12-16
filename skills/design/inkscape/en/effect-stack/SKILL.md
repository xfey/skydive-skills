---
name: inkscape-effect-stack
title: "Live Path Effects stack and flattening"
description: "Manage input geometry, effect order and conversion to final paths."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Path Effects", "LPE", "Effect order", "Flatten"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · livepatheffect-editor.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/livepatheffect-editor.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Live Path Effects stack and flattening

Manage input geometry, effect order and conversion to final paths.

1. Select a path, open **Path → Path Effects** with **⇧⌘7** (**Ctrl+Shift+7**) and search for an effect to add. Available effects depend on the selected object type.

2. Select an effect row and use **N** to edit its handles. The original nodes and the calculated outline may occupy different positions.

![Live Path Effects stack and flattening · Source nodes · Corners · Offset result](./assets/controls.svg)

3. Toggle the eye to bypass a stage. Reorder rows to change the input of later effects. Rounding before an offset produces different corners from rounding afterward.

4. Removing an effect discards its contribution. To bake the displayed geometry into ordinary paths use **Path → Object to Path** (**⇧⌘C**, **Ctrl+Shift+C**) on a copy.
