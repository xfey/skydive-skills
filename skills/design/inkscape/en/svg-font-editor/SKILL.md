---
name: inkscape-svg-font-editor
title: "SVG Font Editor glyphs and kerning pairs"
description: "Map outlines to Unicode and adjust advance widths and pair spacing."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["SVG Font Editor", "Glyphs", "Kerning", "Unicode"]
sources:
  - title: "Inkscape · Guide · Creating Custom Fonts"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-custom-fonts.html"
  - title: "Inkscape · 1.4.2 source · svg-fonts-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/svg-fonts-dialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# SVG Font Editor glyphs and kerning pairs

Map outlines to Unicode and adjust advance widths and pair spacing.

1. Choose **Text → SVG Font Editor**. Add a font and define its family and global metrics. Use **Set up canvas** for a drawing area aligned to those metrics.

2. In **Glyphs** add a glyph and assign its Unicode character. Prepare one path, combining separate contours with **⌘K** (**Ctrl+K**) to preserve counters.

![SVG Font Editor glyphs and kerning pairs · Glyph outline · Advance width · Kerning pair](./assets/controls.svg)

3. Select the outline and use **Get curves** to replace the glyph shape. Set advance width to position the next glyph independently of the visible bounds.

4. In **Kerning** choose two glyphs, add the pair and adjust its value against the sample text. An SVG font definition needs conversion for ordinary desktop font installation.
