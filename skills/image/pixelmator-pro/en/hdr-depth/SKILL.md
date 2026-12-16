---
name: pixelmator-pro-hdr-depth
title: "16-bit color, HDR loading and EDR preview"
description: "Separate channel precision from highlight headroom and choose an HDR delivery format."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["HDR", "EDR", "16-bit", "HEIC"]
sources:
  - title: "Change the color depth of an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa0ae0513d/mac"
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Working with HDR content in Pixelmator Pro"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/working-with-hdr-content-in-pixelmator-pro"
---

# 16-bit color, HDR loading and EDR preview

1. Choose `Image > Color Depth` and select **16 Bits/Channel** for demanding edits. Integer 8-bit and 16-bit channels allow 256 and 65,536 code values respectively.

2. For HDR sources open `Pixelmator Pro > Settings > General` (⌘,) and enable **Load HDR content**. Reopen the source if it was loaded as SDR.

3. Use the toolbar’s **HDR** button to switch editing modes. Greater bit depth reduces rounding errors. HDR allows highlights above SDR reference white.

![8-bit ramp / 16-bit ramp / HDR highlights](./assets/diagram.svg)

4. A display’s extended dynamic range (EDR) determines visible highlight headroom. Check the compatibility notice in General and enable HDR on an external display if required.

5. Use `File > Export` (⌘E) with HDR enabled. HDR HEIC suits Apple workflows, HDR JPEG supports SDR and HDR viewing, and HDR AVIF needs a compatible viewer.

6. Use HDR PNG for archiving or OpenEXR for compositing. Reopen the export with HDR loading enabled to distinguish an SDR preview from loss of highlight data.
