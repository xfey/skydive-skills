---
name: powertoys-resize-presets
title: "Define Image Resizer presets and aspect ratios"
description: "Predict dimensions and cropping for Fit, Fill and Stretch."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Image Resizer", "Fit", "Fill", "Stretch"]
sources:
  - title: "Image Resizer · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/image-resizer"
---

# Define Image Resizer presets and aspect ratios

Predict dimensions and cropping for Fit, Fill and Stretch.

1. Go to **PowerToys Settings > Image Resizer > Sizes > Add new size**. Name the preset and choose pixels, percent, inches or centimeters.

2. For a 1600 × 900 source and an 800 × 800 box, **Fit** takes the smaller scale factor. The entire image remains at 800 × 450.

3. **Fill** takes the larger scale factor and crops the excess at the sides. **Stretch** scales each axis separately and distorts the proportions.

![Fit — 800 × 450 → Fill — 800 × 800 crop → Stretch — 800 × 800 warp](./assets/diagram.svg)

4. Leave one dimension empty for proportional calculation. Select **Save** for a new preset or **Update** for an existing one.

5. In Explorer right-click the images and choose **Resize with Image Resizer**. Select the preset and enable **Make pictures smaller but not larger** to avoid enlarging small originals with a pixel preset.
