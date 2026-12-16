---
name: pixelmator-pro-denoise-deband
title: "Denoise and Deband split comparisons"
description: "Treat random speckle and stepped gradients with separate correction tools."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Denoise", "Deband", "Color Depth"]
sources:
  - title: "Remove color banding in an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix8742a8b3c/mac"
  - title: "Automatically reduce image noise in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/pixb11dfe403/mac"
  - title: "Change the color depth of an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa0ae0513d/mac"
---

# Denoise and Deband split comparisons

1. At `⌘1` inspect the image layer. Irregular grain in a flat patch calls for **Denoise**. Contours that follow a gradual tone change call for **Deband**.

2. Choose `Format > Denoise` (⌃⇧D). Drag the vertical divider across fine texture. The left side shows the original and the right shows the correction.

3. Move **Denoise Intensity** in the bottom toolbar. Reduce it when individual strands merge along with the noise. Click **Done**.

![Random noise / Banding / Smooth ramp](./assets/diagram.svg)

4. For stepped gradients first choose `Image > Color Depth > 16 Bits/Channel`. This provides finer levels for the correction. Changing depth alone cannot reconstruct missing values.

5. Choose `Format > Deband` (⌃⇧B). Sweep the divider across the bands, then click **Done**. This comparison uses automatic smoothing.

6. Inspect the exported gradient too. An indexed palette or strong compression may introduce new steps even after the working image looks smooth.
