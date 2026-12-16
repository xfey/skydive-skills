---
name: inkscape-dropper-sampling
title: "Dropper sampling and alpha transfer"
description: "Sample one pixel, average a region or apply the selected paint outward."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Dropper Tool", "Pick", "Assign", "Alpha"]
sources:
  - title: "Inkscape · Guide · Copying a Color"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/copying-a-color.html"
  - title: "Inkscape · 1.4.2 source · dropper-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/dropper-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Dropper sampling and alpha transfer

Sample one pixel, average a region or apply the selected paint outward.

1. Select the receiver and press **D** for the **Dropper Tool**. Click to set fill or **Shift-click** to set stroke.

2. Drag a circle over the source to average the enclosed pixels. **⌥** (**Alt**) inverts the sampled RGB channels.

![Dropper sampling and alpha transfer · Pixel sample · Area average · Assign alpha](./assets/controls.svg)

3. Use **Pick** to control sampling of alpha and **Assign** to transfer sampled alpha to the destination. Visible blended color can differ from the original transparent paint.

4. **Control-click** (**Ctrl+click**) another object to drop the selection’s color onto it. Add **Shift** to work with the stroke.
