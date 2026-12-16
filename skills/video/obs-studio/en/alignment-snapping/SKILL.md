---
name: obs-studio-alignment-snapping
title: "Source snapping and pixel alignment"
description: "Align sources to canvas guides, bypass snapping temporarily and position an item numerically."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Source Alignment Snapping", "Snap Sensitivity", "Center to screen"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Source snapping and pixel alignment

The preview scales a canvas into the workspace. Source positions use canvas pixels even when the preview is reduced.

1. In `Settings > General > Source Alignment Snapping` enable the edge, center and other-source targets independently. Increase `Snap Sensitivity` for a wider capture distance.

2. Drag inside the item to move it. Hold **⌘** (**Ctrl** on Windows/Linux) during the drag to bypass snapping without changing the preferences.

3. With the bounding box selected in Preview, tap an arrow key to nudge by one canvas pixel. Lock the row when aligned to protect it from dragging.

![Guides on the canvas edge, at its center and beside another source](./assets/diagram.svg)

4. Use `Transform > Center to screen` with **⌘D** (**Ctrl+D**) for both axes. `Center Horizontally` preserves Y and `Center Vertically` preserves X.

5. For a top-left anchor and no rotation, center a w × h item at **((W−w)/2, (H−h)/2)** on a W × H canvas. Enter coordinates with **⌘E** (**Ctrl+E**).
