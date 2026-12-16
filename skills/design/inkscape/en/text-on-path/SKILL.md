---
name: inkscape-text-on-path
title: "Text on a path and baseline direction"
description: "Control text start position, side and orientation while retaining editable text."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Put on Path", "Reverse", "startOffset", "Remove from Path"]
sources:
  - title: "Inkscape · Guide · Putting Text on a Path"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/putting-text-on-path.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Text on a path and baseline direction

Control text start position, side and orientation while retaining editable text.

1. Select a regular text object and one path with **S**, then choose **Text → Put on Path**. The original path becomes the baseline.

2. Edit the curve with **N**. Change text alignment or adjust the textPath element’s startOffset in **Edit → XML Editor** to position the line. Text extending beyond the available length may disappear.

![Text on a path and baseline direction · Baseline · Put on Path · Reverse path](./assets/controls.svg)

3. Select the baseline alone and choose **Path → Reverse** to change direction and side. Use vertical kerning to adjust distance from the curve.

4. Remove the path’s stroke and fill to hide it while keeping the dependency. **Text → Remove from Path** detaches the editable text.
