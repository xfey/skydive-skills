---
name: inkscape-pattern-fill
title: "Pattern fill editor and tile transforms"
description: "Control tile spacing, phase and size independently of the painted shape."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pattern editor", "Objects to Pattern", "Gap", "Tile offset"]
sources:
  - title: "Inkscape · Guide · Modifying Patterns"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/modifying-patterns.html"
  - title: "Inkscape · 1.4.2 source · pattern-editor.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/pattern-editor.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Pattern fill editor and tile transforms

Control tile spacing, phase and size independently of the painted shape.

1. Open **Object → Fill and Stroke → Fill** and select **Pattern**. Choose a library entry or a pattern already in the document.

2. In the pattern editor link X and Y scales for proportional resizing. Unlink to stretch a single axis. Set orientation to rotate the tile lattice.

![Pattern fill editor and tile transforms · Tile source · Tile spacing · Rotation](./assets/controls.svg)

3. Offsets change where the repeat starts. Horizontal and vertical gaps change the distance between tiles. Use **N** for on-canvas position, rotation and scale handles.

4. Create a custom tile with **Object → Pattern → Objects to Pattern** (**⌥I**, **Alt+I**). **⇧⌥I** (**Shift+Alt+I**) recovers tile artwork from the pattern.
