---
name: inkscape-duplicate-paste
title: "Duplicate, paste in place and transfer style"
description: "Reuse coordinates, dimensions or paint without linking object geometry."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Duplicate", "Paste in Place", "Paste Style", "Paste Size"]
sources:
  - title: "Inkscape · Guide · Copying and Duplicating Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/copy-and-duplicate.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Duplicate, paste in place and transfer style

Reuse coordinates, dimensions or paint without linking object geometry.

1. Press **⌘D** (**Ctrl+D**) for a duplicate directly above the original. It is selected immediately and leaves the clipboard unchanged.

2. Copy with **⌘C** (**Ctrl+C**). Use **⌥⌘V** (**Ctrl+Alt+V**) for paste in place to retain the source coordinates in the destination layer.

![Duplicate, paste in place and transfer style · Duplicate · Paste style · Paste size](./assets/controls.svg)

3. Select targets and use **⇧⌘V** (**Ctrl+Shift+V**) to paste the copied style. Fill, stroke and other style properties can change together.

4. Under **Edit → Paste**, choose size, width or height. The separate variants size each target individually instead of fitting their combined bounds.
