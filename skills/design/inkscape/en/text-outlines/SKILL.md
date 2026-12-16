---
name: inkscape-text-outlines
title: "Text to glyphs and path outlines"
description: "Choose between separate editable characters and font-independent outlines."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Text to Glyphs", "Text to Path", "Object to Path", "Counters"]
sources:
  - title: "Inkscape · Guide · Editing Nodes on a Geometrical Shape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/objects-to-paths.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Text to glyphs and path outlines

Choose between separate editable characters and font-independent outlines.

1. Finish text layout using **T** and keep an editable original. Resolve missing fonts, substitutions and overflowing frames before conversion.

2. Use **Text → Text to Glyphs** to split a string into separate glyph objects when individual placement is needed. Continuous paragraph editing is lost.

![Text to glyphs and path outlines · Text run · Separate glyphs · Outline nodes](./assets/controls.svg)

3. For font-independent curves select the text and press **⇧⌘C** (**Ctrl+Shift+C**) for **Path → Object to Path**. The characters become path geometry.

4. Ungroup with **⇧⌘G** (**Ctrl+Shift+G**) if needed for individual outlines. Keep counters in compound paths so the holes survive subsequent edits.
