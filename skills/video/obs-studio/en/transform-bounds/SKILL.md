---
name: obs-studio-transform-bounds
title: "Transform anchors and bounding box scaling"
description: "Calculate inner fit, outer cover and stretch, then align or clip the result within the box."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Transform", "Bounding Box Type", "Crop to Bounding Box"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/en-US.ini"
---

# Transform anchors and bounding box scaling

Select a source and press **⌘E** (**Ctrl+E** on Windows/Linux) for `Transform > Edit Transform`. Position anchors the item, while the bounds govern how its picture fits.

1. In OBS 31 use `Bounding Box Type`. Newer panels label this `Bounds Type`. For a W × H box and w × h picture compute **x = W/w** and **y = H/h**.

2. `Scale to inner bounds` (`Fit`) uses min(x, y). A 16∶9 image in a 160 × 120 box occupies 160 × 90. `Maximum size only` also caps the scale at 1.

3. `Scale to outer bounds` (`Cover`) uses max(x, y). Enable `Crop to Bounding Box` (`Crop Bounds`) to trim overflow. `Alignment in Bounding Box` (`Bounds Alignment`) determines which edge stays visible.

![A 16∶9 picture fitted, covered and stretched inside 160 × 120 bounds](./assets/diagram.svg)

4. `Stretch to bounds` (`Stretch`) applies x and y separately, changing proportions. Use **⌘F** (**Ctrl+F**) to fit to the canvas or **⌘S** (**Ctrl+S**) to stretch to it.

5. For exact placement use `Position` and `Rotation`. **⌘R** (**Ctrl+R**) invokes `Reset Transform`, clearing item cropping as well.
