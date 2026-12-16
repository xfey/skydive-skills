---
name: inkscape-path-conversion
title: "Object to Path and Stroke to Path"
description: "Choose editable centerline nodes or an outline that includes stroke thickness."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Object to Path", "Stroke to Path", "Node Tool", "Outline"]
sources:
  - title: "Inkscape · Guide · Editing Nodes on a Geometrical Shape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/objects-to-paths.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Object to Path and Stroke to Path

Choose editable centerline nodes or an outline that includes stroke thickness.

1. Use **Path → Object to Path** with **⇧⌘C** (**Ctrl+Shift+C**) for a parametric shape. Its editable shape handles give way to path nodes.

2. Select with **N**. The stroke is still paint applied along the geometry. Width and joins remain adjustable in Fill and Stroke.

![Object to Path and Stroke to Path · Live shape · Centerline · Stroke outline](./assets/controls.svg)

3. To include the actual stroke area in a Boolean, use **Path → Stroke to Path** with **⌥⌘C** (**Ctrl+Alt+C**). Set width, caps and joins before conversion.

4. Inspect the resulting objects. A painted fill and stroke can yield grouped parts. Ungroup before selecting only the former stroke outline.
