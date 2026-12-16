---
name: macos-preview-batch-export
title: "Batch conversion and image sets as PDF"
description: "Write a separate converted file per image or collect the selection in one PDF."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Export Selected Images", "Quality", "Selection in Preview"]
sources:
  - title: "Convert image file types · Apple Support"
    url: "https://support.apple.com/guide/preview/convert-image-file-types-prvw1012/mac"
  - title: "Print PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/print-pdfs-and-images-prvw15175/mac"
  - title: "Change Preview settings · Apple Support"
    url: "https://support.apple.com/guide/preview/change-preview-settings-prvw5518ecc0/mac"
---

# Batch conversion and image sets as PDF

Write a separate converted file per image or collect the selection in one PDF.

1. In `Preview > Settings > Images` enable **Open groups of files in the same window**. Open the group together, choose `View > Thumbnails`, click a thumbnail and press `⌘A`.

2. Choose `File > Export Selected Images` (some releases show a file count). Pick a destination folder and expand **Options** if the format controls are hidden.

3. Choose **Format** once for all outputs. Adjust **Quality** for JPEG or choose PNG to preserve transparency. Confirm the destination to write individual files.

![Selection · 3 files  /  Export · 3 JPEGs  /  Print · 1 PDF](./assets/diagram.svg)

4. For one PDF, arrange thumbnails in reading order and select them. Press `⌘P`, then choose **Selection in Preview**.

5. Set `Layout > Pages per Sheet` to 1. In **Preview**, choose `Scale to Fit > Print Entire Image` to retain all edges.

6. Check page order in the print preview, then use `PDF > Save as PDF`. The resulting pages inherit the print dialog’s paper size.
