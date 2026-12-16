---
name: inkscape-path-offsets
title: "Inset, Outset and linked offsets"
description: "Change contour distance without scaling the original geometry about a center."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Inset", "Outset", "Dynamic Offset", "Linked Offset"]
sources:
  - title: "Inkscape · Guide · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Inset, Outset and linked offsets

Change contour distance without scaling the original geometry about a center.

1. Select a closed path. **Path → Inset** contracts its boundary and **Outset** expands it by the configured step. Interior holes react in the opposite direction.

2. Use **Path → Dynamic Offset** (**⌘J**, **Ctrl+J**) for a draggable distance. Switch to **N** and move the diamond across the original contour to change sign.

![Inset, Outset and linked offsets · Inset · Outset · Linked offset](./assets/controls.svg)

3. **Linked Offset** (**⌥⌘J**, **Ctrl+Alt+J**) creates a separate dependent object. Edit the source to update the derived boundary or style the offset independently.

4. Narrow gaps can close when twice the offset reaches their width. Convert the offset with **Object to Path** to freeze its current contour.
