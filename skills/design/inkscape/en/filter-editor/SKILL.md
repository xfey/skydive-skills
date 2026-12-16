---
name: inkscape-filter-editor
title: "Filter Editor inputs and regions"
description: "Route primitive outputs and leave room for displaced or blurred pixels."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Filter Editor", "Source Alpha", "Gaussian Blur", "Merge"]
sources:
  - title: "Inkscape · Guide · Filters"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/filters.html"
  - title: "Inkscape · 1.4.2 source · filter-effects-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/filter-effects-dialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Filter Editor inputs and regions

Route primitive outputs and leave room for displaced or blurred pixels.

1. Open **Filters → Filter Editor**. Create a filter and enable its checkbox for the selected object. Several objects may reference one definition.

2. Add **Gaussian Blur** and connect its input to **Source Alpha** for a silhouette or **Source Graphic** to include color. Set horizontal and vertical deviations.

![Filter Editor inputs and regions · Source Alpha · Gaussian Blur · Offset and merge](./assets/controls.svg)

3. Feed the blur into **Offset** and set X/Y displacement. Use **Merge** with the offset result first and the source graphic last to keep the original on top.

4. Expand the filter region on sides where effects extend past the object. A margin near three standard deviations plus displacement usually contains the visible blur.
