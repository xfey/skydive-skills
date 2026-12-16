---
name: pixelmator-pro-web-compression
title: "Export for Web and compression preview"
description: "Compare WebP, JPEG and PNG compression, manage sRGB conversion and locate AVIF and HEIC."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Export for Web", "WebP", "PNG", "AVIF", "HEIC"]
sources:
  - title: "Export a document for the web in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixdae75632d/mac"
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Export an image or video for the web"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images/export-an-image-or-video-for-the-web"
---

# Export for Web and compression preview

1. Choose `File > Export for Web` (`K` or ⇧⌘E) or use the Share button. Double-click the filename under the thumbnail, rename it and choose an output type.

2. For JPEG or WebP, lower Quality to reduce file size. Control-click the canvas and toggle **Hide Optimized Preview** or **Show Optimized Preview** to compare fine edges and gradients.

3. For PNG enable **Use advanced compression** first. **Use 256-color palette** reduces the color count and can introduce banding. Inspect semitransparent edges before choosing it.

![Full tones / Palette limit / Compression blocks](./assets/diagram.svg)

4. Click **Add Format** to compare multiple outputs. Save the current combination via the Settings button and the plus in its menu. Name the preset and press Return.

5. Web export converts to sRGB by default. To keep the source space open **More** and deselect **Convert to sRGB**. Web export strips metadata.

6. Use `File > Export` (⌘E) for metadata retention options or to choose **AVIF** or **HEIC** from Format. These formats use the standard export dialog.
