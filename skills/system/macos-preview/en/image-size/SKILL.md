---
name: macos-preview-image-size
title: "Resampling, resolution and print size"
description: "Change pixel dimensions independently from the intended physical print size."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Adjust Size", "Resample image", "Scale proportionally", "Fit into"]
sources:
  - title: "Crop, resize, or rotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/crop-resize-or-rotate-an-image-prvw2015/mac"
  - title: "View information about PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac"
  - title: "Change Preview settings · Apple Support"
    url: "https://support.apple.com/guide/preview/change-preview-settings-prvw5518ecc0/mac"
---

# Resampling, resolution and print size

Change pixel dimensions independently from the intended physical print size.

1. `Tools > Adjust Size` opens dimensions and **Resolution**. Choose pixels, a physical unit or percent beside **Width** and **Height**.

2. Enable **Scale proportionally** to link dimensions. **Fit into** presets set a bounding box, so one side can be shorter than its preset value.

3. Clear **Resample image** to preserve all pixels. Changing resolution alone changes intended print density, often called DPI. Width in inches equals pixels divided by pixels per inch.

![3000 px · 300 ppi  /  3000 px · 150 ppi  /  1500 px · 150 ppi](./assets/diagram.svg)

4. At 100% print scale, a 3000-pixel image spans 10 inches at 300 ppi or 20 inches at 150 ppi.

5. Select **Resample image** to change pixel count. At a fixed 10 inches, 150 ppi now requires only 1500 pixels. Reducing the count discards detail.

6. Read the size estimate before clicking **OK**. Press `⌘I` to check the resulting dimensions. Zooming the window leaves those dimensions unchanged.
