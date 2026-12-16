---
name: pixelmator-pro-refine-selection
title: "Select and Mask for soft edges, hair and fur"
description: "Separate contour rounding, feathering and expansion from edge-aware refinement."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Select and Mask", "Smart Refine", "Softness"]
sources:
  - title: "Modify selections in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix6e781ba66/mac"
  - title: "Convert a selection to a mask in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/d75p183x6p5k/mac"
  - title: "Add and edit bitmap masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix9feaf6a04/mac"
  - title: "Decontaminate image colors in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixb5695f282/5.0/mac/27"
---

# Select and Mask for soft edges, hair and fur

1. With a selection active choose `Edit > Select and Mask` (⌥⌘R). The overlay marks excluded pixels. For an existing mask Control-click its thumbnail and choose **Refine Mask**.

2. Increase **Roundness** to smooth small zigzags. It also rounds corners, so keep it low along sharp geometry.

3. **Softness** feathers opacity across the edge. Drag **Expand** right to grow the selection or left to contract a fringe.

![Round corners / Feather edge / Expand outward](./assets/diagram.svg)

4. Click **Smart Refine** for fine hair or fur. The shortcut for automatic refinement is `⌥⇧⌘R`. Heavy smoothing can discard the strands it finds.

5. Choose **Refine Edge Brush**. Adjust Brush Size to straddle the uncertain band, then brush with + to include detail or − to remove spill from the selection.

6. Set **Output** to **Selection** for more editing, **Mask** for the current layer or **New Layer with Mask** for a masked duplicate. Click **Apply**. For a leftover color fringe, select the content layer and choose `Format > Image > Decontaminate Colors`.
