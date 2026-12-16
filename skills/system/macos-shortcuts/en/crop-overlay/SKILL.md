---
name: macos-shortcuts-crop-overlay
title: "Crop Image anchors and Overlay Image placement"
description: "Set the crop rectangle, then control the foreground and background independently."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Crop Image", "Overlay Image", "Position"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# Crop Image anchors and Overlay Image placement

Set the crop rectangle, then control the foreground and background independently.

1. Add **Crop Image** and click the position field. Choose a center or corner anchor, then enter width and height in pixels.

2. For a custom position set the starting coordinates relative to the top-left corner. Cropping discards the area outside the rectangle.

3. Add **Overlay Image**. In the phrase “Overlay … on …” assign the foreground to the first image and the base canvas to the second.

![Crop Image — Center • 600 × 600 → Overlay Image — Foreground on base → Position — Bottom right](./assets/diagram.svg)

4. Enable **Show Image Editor** to drag and scale the overlay at runtime. Disable it to expose fixed placement parameters for repeated runs.

5. Set the position and size, then inspect the composite with **Quick Look**. A transparent foreground reveals the base around its opaque pixels.
