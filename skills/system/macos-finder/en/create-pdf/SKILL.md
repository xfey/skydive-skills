---
name: macos-finder-create-pdf
title: "Create a PDF in selection order"
description: "Combine images and existing PDFs in Finder while controlling the first page and output name."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Quick Actions", "Create PDF", "Selection order"]
sources:
  - title: "Combine files into a PDF · Apple Support"
    url: "https://support.apple.com/guide/mac-help/combine-files-into-a-pdf-mchl21ac2368/mac"
  - title: "Perform quick actions in the Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/perform-quick-actions-in-the-finder-on-mac-mchl97ff9142/26/mac/26"
---

# Create a PDF in selection order

Combine images and existing PDFs in Finder while controlling the first page and output name.

1. Control-click a selection of images or PDFs and choose `Quick Actions > Create PDF`. The selection order determines the document order.

2. For a specific sequence, first clear the selection. Click the opening file, then `⌘`-click each remaining file in the intended order.

3. A multipage PDF contributes its pages together. To interleave pages from different documents, rearrange thumbnails in Preview after combining.

![First selection → Cover.png → page 1 · Next selection → Text.pdf → pages 2–4 · Last selection → Map.jpg → page 5](./assets/diagram.svg)

4. For repeated use, turn on `View > Show Preview` and check **Show Quick Actions** under `View > Show Preview Options`. Look for **Create PDF** or **More** at the bottom.

5. Finder bases the generated name on the first item. Select the new PDF and press Return to rename it. The source files remain available.

6. Press Space on the result to check page order. If Create PDF disappears, remove unsupported types from the selection and try again.
