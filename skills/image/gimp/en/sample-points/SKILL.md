---
name: gimp-sample-points
title: "Color picker and live sample points"
description: "Compare one-layer and composite readings at fixed image coordinates."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Sample Points", "Color Picker", "Sample merged", "RGB", "Workspace"]
sources:
  - title: "GIMP 3.0 — Sample Points Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-sample-point-dialog.html"
  - title: "GIMP 3.0 — Color Picker"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-color-picker.html"
---

# Color picker and live sample points

A picker sets a color once. Sample points report changing values as layers and effects change.

`Windows > Dockable Dialogs > Sample Points`

1. Hold **Cmd** (Windows/Linux **Ctrl**) and drag from a ruler onto the image. Release over a pixel to pin its coordinates.
2. Repeat for a second tone. Set the readout format for each point to RGB or another model from its menu.
3. Toggle **Sample merged** in the dialog menu to compare the visible composite with the active layer.

![Pick pixel · Fixed points · RGB values](./assets/diagram.svg)

4. For a single reading press **O**. Turn on averaging and increase the radius to suppress isolated noisy pixels.
5. Drag a point with the color picker to relocate it. Drop it on a ruler to delete it.
