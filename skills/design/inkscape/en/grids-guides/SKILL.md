---
name: inkscape-grids-guides
title: "Grid geometry and precision guides"
description: "Build a repeating coordinate system or position individual angled construction lines."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Guides", "Rectangular Grid", "Axonometric Grid", "Modular Grid"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Grid geometry and precision guides

Build a repeating coordinate system or position individual angled construction lines.

1. Open **File → Document Properties → Grids** with **⇧⌘D** (**Ctrl+Shift+D**). Add a rectangular grid and set origin and X/Y spacing. **#** toggles grid visibility.

2. Choose an axonometric grid for two sloping axes or a modular grid for blocks separated by gutters. Enable grid snapping separately.

![Grid geometry and precision guides · Rectangular · Axonometric · Guide angle](./assets/controls.svg)

3. Drag from a ruler to add a guide. Double-click the guide to enter its anchor coordinates and angle. Hold **Shift** and drag the line to rotate around the anchor.

4. Use **Object → Objects to Guides** (**Shift+G**) to replace suitable geometry with guides. Duplicate first to retain the source. The vertical bar key toggles guides.
