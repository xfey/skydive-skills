---
name: pixelmator-pro-raw-layers
title: "RAW layers, reprocessing and original export"
description: "Retain sensor data while correcting tone or recovering from pixel edits."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["RAW", "Reprocess RAW", "16-bit"]
sources:
  - title: "Work with RAW files in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix260d78823/mac"
  - title: "About color management in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-hk/guide/pixelmator-pro/pix91010c515/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
---

# RAW layers, reprocessing and original export

1. Use `⌘O` to open a supported RAW file or `⇧⌘V` to insert it from Finder. Confirm the **RAW** badge in Layers before processing.

2. RAW layers are displayed and processed at 16 bits even in an 8-bit document. Other layers and the eventual output still depend on document and export settings.

3. Press `A` on the RAW layer. Set White Balance and Exposure before recovering Highlights and Shadows to use available sensor detail.

![Sensor original / Editable grade / Rendered copy](./assets/diagram.svg)

4. After destructive pixel edits, Control-click the RAW layer and choose **Reprocess RAW** to undo those edits from the source. Keep a duplicate if the painted version matters.

5. Control-click and choose **Export RAW** to write an unadjusted file in the original camera format. Name it in **Save As**.

6. Use `File > Export` (⌘E) for a rendered result such as TIFF. Save a Pixelmator Pro document to retain the layer and its controls.
