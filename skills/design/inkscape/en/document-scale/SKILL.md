---
name: inkscape-document-scale
title: "Document units and SVG scale"
description: "Separate the physical page size, ruler units and coordinate range of the viewBox."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Document Properties", "Display units", "viewBox", "Page scale"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Document units and SVG scale

Separate the physical page size, ruler units and coordinate range of the viewBox.

1. Open **File → Document Properties** with **⇧⌘D** (**Ctrl+Shift+D**). Set the page format or enter width and height with a physical unit.

2. Change display units to read rulers and controls in the preferred unit. Changing the readout alone leaves path coordinates intact.

![Document units and SVG scale · 100 mm · 400 units · Fit selection](./assets/controls.svg)

3. Compare the SVG width with the viewBox width. A 100 mm page spanning 400 user units gives 4 units per mm along X. Use the same ratio on Y for uniform scale.

4. Changing the viewBox with fixed page dimensions changes how existing coordinates fit. For a tighter page around selected art use **⇧⌘R** (**Ctrl+Shift+R**).
