---
name: inkscape-vertical-text
title: "Writing direction and line spacing"
description: "Set vertical columns, glyph orientation and baseline spacing independently."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Text Tool", "Vertical text", "Glyph orientation", "Baseline spacing"]
sources:
  - title: "Inkscape · Guide · Writing Text"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/writing-text.html"
  - title: "Inkscape · 1.4.2 source · text-toolbar.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/toolbar/text-toolbar.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Writing direction and line spacing

Set vertical columns, glyph orientation and baseline spacing independently.

1. Use **Text (T)** and select the text object. In the controls bar choose horizontal writing or vertical columns progressing right to left or left to right.

2. For vertical text choose automatic glyph orientation, upright glyphs or sideways forms. Compare mixed Latin and CJK runs before applying one orientation throughout.

![Writing direction and line spacing · Horizontal lines · Vertical columns · Baseline spacing](./assets/controls.svg)

3. Horizontal left-to-right or right-to-left direction controls reading order. Alignment places the text relative to its anchor. These controls have different effects.

4. Set spacing between baselines with a relative unit for proportional leading or an absolute unit for a fixed interval. Font size changes affect relative leading.
