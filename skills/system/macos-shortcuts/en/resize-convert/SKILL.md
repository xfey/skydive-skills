---
name: macos-shortcuts-resize-convert
title: "Resize Image and Convert Image settings"
description: "Control pixel dimensions separately from output format, quality and metadata."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Resize Image", "Convert Image", "Preserve Metadata"]
sources:
  - title: "Action connections · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/action-connections-apda850ab0e1/7.0/mac/26"
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# Resize Image and Convert Image settings

Control pixel dimensions separately from output format, quality and metadata.

1. Search for **Resize Image** and select the original image token. Choose the width-based size mode and enter the target pixel width.

2. Keep the height on **Auto** to preserve aspect ratio. A 2400 × 1600 image scaled to 1200 pixels wide becomes 1200 × 800.

3. For a fixed frame with different proportions, crop to the target ratio first. Setting both dimensions can stretch the image.

![Source — 2400 × 1600 → Resize Image — 1200 × Auto → Convert Image — 1200 × 800 JPEG](./assets/diagram.svg)

4. Add **Convert Image** and choose the format. Expand JPEG to set quality or choose PNG to preserve transparency.

5. Review **Preserve Metadata** before saving. Click the output token and read its **Width** or **Height** to inspect the resized dimensions.
