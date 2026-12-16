---
name: inkscape-palette-swatches
title: "Palettes and document swatches"
description: "Apply fixed palette colors or link objects to one editable swatch."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Palette", "Swatches", "Document swatches", "Pin swatch"]
sources:
  - title: "Inkscape · Guide · The Color Palette"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/palette.html"
  - title: "Inkscape · 1.4.2 source · swatches.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/swatches.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Palettes and document swatches

Apply fixed palette colors or link objects to one editable swatch.

1. Click a bottom palette chip for fill or **Shift-click** for stroke. Use the palette menu to switch libraries or load a supported palette file.

2. Open **View → Swatches** with **⇧⌘W** (**Ctrl+Shift+W**) for a larger searchable palette. Pin frequently used colors from their context menu.

![Palettes and document swatches · Palette · Shared swatch · Linked colors](./assets/controls.svg)

3. For a shared definition, choose the swatch paint mode in **Fill and Stroke** and create or select a document swatch. Apply that same swatch to other objects.

4. Edit the document swatch to update its users. Applying a plain palette color replaces the link on the targeted paint channel.
