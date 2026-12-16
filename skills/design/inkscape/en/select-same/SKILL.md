---
name: inkscape-select-same
title: "Select Same and attribute searches"
description: "Expand a sample selection by paint or search across named object attributes."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Select Same", "Fill Color", "Stroke Style", "Find/Replace"]
sources:
  - title: "Inkscape · Guide · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 source · find.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/find.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Select Same and attribute searches

Expand a sample selection by paint or search across named object attributes.

1. Select one reference object. Open **Edit → Select Same** and choose **Fill Color** or **Stroke Color** to match one paint channel.

2. Use **Stroke Style** for line properties or **Fill and Stroke** for a combined match. **Object Type** (**⇧⌥A**, **Shift+Alt+A**) finds peers regardless of color.

![Select Same and attribute searches · Fill color · Stroke style · Find by ID](./assets/controls.svg)

3. For labels, IDs or text open **Edit → Find/Replace** with **⌘F** (**Ctrl+F**). Choose the search scope and restrict object types first.

4. Choose text content or properties as the search target. A visible label and an XML ID can differ. Select matches before replacing values.
