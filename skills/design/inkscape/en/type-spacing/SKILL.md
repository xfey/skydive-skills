---
name: inkscape-type-spacing
title: "Kerning, tracking and baseline shifts"
description: "Separate pair adjustments, range spacing and per-character rotation."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Kerning", "Letter spacing", "Subscript", "Superscript", "Character rotation"]
sources:
  - title: "Inkscape · Guide · Moving and Rotating Letters"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/moving-and-rotating-letters.html"
  - title: "Inkscape · 1.4.2 source · text-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/text-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Kerning, tracking and baseline shifts

Separate pair adjustments, range spacing and per-character rotation.

1. With **Text (T)** put the caret between letters in ordinary text. **⌥←/→** (**Alt+Left/Right**) changes horizontal kerning by a screen step. Add **Shift** for ten steps.

2. Select a range and set letter spacing or word spacing in the toolbar. **⌥,** and **⌥.** (**Alt+,** and **Alt+.**) tighten or loosen letter spacing.

![Kerning, tracking and baseline shifts · Pair kerning · Letter spacing · Subscript](./assets/controls.svg)

3. Use **⌥↑/↓** (**Alt+Up/Down**) for vertical kerning. Enter degrees in the character rotation field to turn selected glyphs individually.

4. Use the superscript or subscript toggles for reduced raised or lowered text. **Text → Remove Manual Kerns** clears manual character positioning.
