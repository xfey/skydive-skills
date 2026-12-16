---
name: capture-one-mask-refinement
title: "Mask visibility, inversion and edge refinement"
description: "Inspect density in grayscale and edge placement in the colored overlay before changing mask geometry."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Grayscale Mask", "Invert Mask", "Feather Mask", "Refine Mask", "Rasterize Mask"]
sources:
  - title: "Displaying masked areas"
    url: "https://support.captureone.com/hc/en-us/articles/360002623258-Displaying-masked-areas"
  - title: "Overview of Layers and Masks"
    url: "https://support.captureone.com/hc/en-us/articles/360002601658-Overview-of-Layers-and-Masks"
  - title: "Add a feather to the mask edge"
    url: "https://support.captureone.com/hc/en-us/articles/360002632858-Add-a-feather-to-the-mask-edge"
  - title: "Refining the mask edge"
    url: "https://support.captureone.com/hc/en-us/articles/360002623297-Refining-the-mask-edge"
---

# Mask visibility, inversion and edge refinement

Inspect density in grayscale and edge placement in the colored overlay before changing mask geometry.

1. Select a layer. Press **M** for the default red overlay or **⌥M** (Windows **Alt+M**) for grayscale. White receives the full adjustment, gray a fraction and black none.

2. Right-click the layer and choose **Invert Mask** (**⇧M** / **Shift+M** in sets mapped to it). Coverage of 25% becomes 75%. Lowering layer opacity instead scales both regions.

![M (Overlay) · Grayscale (White applies) · Feather (Soft edge) · Invert (Swap coverage)](./assets/controls.svg)

3. At 100%, use **Refine Mask** for edge-aware cleanup (radius up to 300 px) or **Feather Mask** for even softening (up to 100 px). Start near 10 px and narrow it for hard edges.

4. **Rasterize Mask** commits editable gradients to pixels. Duplicate the layer first if you need to retain the handles. Applying Refine or Feather to a gradient can prompt for this conversion.
