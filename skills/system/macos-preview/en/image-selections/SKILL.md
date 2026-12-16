---
name: macos-preview-image-selections
title: "Selection tools, Smart Lasso and image crops"
description: "Trace complex edges, invert a selection or crop to a measured rectangle."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Elliptical Selection", "Smart Lasso", "Invert Selection", "Crop"]
sources:
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
  - title: "Remove a background or extract an image · Apple Support"
    url: "https://support.apple.com/guide/preview/remove-a-background-or-extract-an-image-prvw15636/mac"
  - title: "Crop, resize, or rotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/crop-resize-or-rotate-an-image-prvw2015/mac"
---

# Selection tools, Smart Lasso and image crops

Trace complex edges, invert a selection or crop to a measured rectangle.

1. Press `⇧⌘A` to show the Markup toolbar, then open **Selection Tools**. **Rectangular Selection** defines a crop box. **Elliptical Selection** selects an oval for copying or deletion.

2. Use **Lasso Selection** for a freehand boundary. With **Smart Lasso**, keep the actual edge inside the thick band so Preview can follow contrast changes.

3. Join the ends to close the path. Releasing early connects them with a straight segment that may cut across the subject.

![Rectangle · Bounds  /  Ellipse · Inside  /  Lasso · Follow edge](./assets/diagram.svg)

4. Press `⌘C` then `⌘N` for an isolated copy. To clear everything outside, choose `Edit > Invert Selection` and press `Delete`. Accept PNG conversion if needed for transparency.

5. For a precise rectangular crop, move the selection or drag its corners and check the dimensions under `⌘I` → **Crop Inspector**. Use `Tools > Crop` (`⌘K`).

6. An image crop discards outer pixels in the saved result. Use `File > Duplicate` before cropping if the full canvas matters.
