---
name: capture-one-brush-edges
title: "Brush flow, Auto Mask and Magic Brush tolerance"
description: "A normal brush deposits mask density along a stroke. Magic Brush expands from sampled colors into similar areas."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Draw Mask", "Flow", "Magic Brush", "Auto Mask"]
sources:
  - title: "Modifying the Opacity and Flow sliders in the brush settings"
    url: "https://support.captureone.com/hc/en-us/articles/360002617917-Modifying-the-Opacity-and-Flow-sliders-in-the-brush-settings"
  - title: "Enabling Auto Mask (edge detection) option in brush settings"
    url: "https://support.captureone.com/hc/en-us/articles/360002625958-Enabling-Auto-Mask-edge-detection-option-in-brush-settings"
  - title: "Magic Brush"
    url: "https://support.captureone.com/hc/en-us/articles/4403193308049-Magic-Brush"
  - title: "Displaying masked areas"
    url: "https://support.captureone.com/hc/en-us/articles/360002623258-Displaying-masked-areas"
---

# Brush flow, Auto Mask and Magic Brush tolerance

A normal brush deposits mask density along a stroke. Magic Brush expands from sampled colors into similar areas.

1. Select an adjustment layer and press **B**. Right-click in the Viewer. **Hardness** sets edge softness, **Opacity** limits density, and **Flow** controls buildup during a stroke.

2. For gradual buildup try 100% Opacity with 10% Flow. Press **M** for the red overlay. Use **E** to erase spill.

![Flow (Repeated passes) · Auto Mask (Trace the edge) · Magic Brush (Sample and expand)](./assets/controls.svg)

3. Enable **Auto Mask** and use short strokes along contrast boundaries. The brush samples color and brightness locally. Auto Mask also works with the eraser.

4. Cycle to **Magic Brush** with **⇧B** (Windows **Shift+B**). Scribble inside the area. Lower **Tolerance** to narrow the colors, raise **Refine Edge** for a softer boundary. Hold **⌥** (Windows **Alt**) to erase.
