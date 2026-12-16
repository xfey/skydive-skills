---
name: macos-preview-adjust-color
title: "Histogram levels and color adjustments"
description: "Set black, midtone and white points before fine-tuning color and detail."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Adjust Color", "Auto Levels", "Exposure", "Reset All"]
sources:
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
  - title: "Revert changes to PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/revert-changes-to-pdfs-and-images-prvwf4697c5a/mac"
---

# Histogram levels and color adjustments

Set black, midtone and white points before fine-tuning color and detail.

1. `Tools > Adjust Color` (`⌥⌘C`) displays a histogram from shadows on the left to highlights on the right. **Auto Levels** sets a starting range.

2. Drag the black and white handles inward to the edges of the histogram. Passing into the peaks clips shadow or highlight detail. Move the center handle to redistribute midtones.

3. **Exposure** shifts overall brightness. **Contrast** separates light and dark. Use **Highlights** and **Shadows** to target the two ends more selectively.

![Black point · Shadows  /  Midpoint · Midtones  /  White point · Highlights](./assets/diagram.svg)

4. **Temperature** moves between cool and warm. **Tint** balances green and magenta. Correct a neutral area before increasing **Saturation**.

5. **Sepia** adds a brown cast. Judge **Sharpness** at actual size (`⌘0`) and reduce it if halos appear around edges.

6. Click **Reset All** to clear panel adjustments. For a previously saved state use `File > Revert To > Browse All Versions` when versions are available.
