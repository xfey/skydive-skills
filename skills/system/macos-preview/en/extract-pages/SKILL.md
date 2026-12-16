---
name: macos-preview-extract-pages
title: "Extract PDF pages or render a page as an image"
description: "Choose between a page subset, a printed copy and a raster image."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Selection in Preview", "Save as PDF", "PNG"]
sources:
  - title: "Add, delete, or move PDF pages · Apple Support"
    url: "https://support.apple.com/guide/preview/add-delete-or-move-pdf-pages-prvw11793/mac"
  - title: "Print PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/print-pdfs-and-images-prvw15175/mac"
  - title: "Remove a background or extract an image · Apple Support"
    url: "https://support.apple.com/guide/preview/remove-a-background-or-extract-an-image-prvw15636/mac"
---

# Extract PDF pages or render a page as an image

Choose between a page subset, a printed copy and a raster image.

1. `View > Thumbnails` (`⌥⌘2`) exposes the PDF’s pages. `⌘`-click disjoint pages or `⇧`-click the end of a range in the sidebar.

2. Drag the selected thumbnails together to the desktop. Preview creates a separate PDF from those pages, leaving the source intact.

3. For a print copy, press `⌘P` and select **Selection in Preview**. Check the page count in the print preview. Choose `PDF > Save as PDF`.

![Select · 1 + 3  /  Desktop · 2 pages  /  PNG · 1 page](./assets/diagram.svg)

4. Printing applies paper size and scaling and flattens annotations. Prefer dragging if the new PDF needs editable markup.

5. To use image tools, select just one thumbnail. Choose `File > Export`, set **Format** to PNG and set the resolution if offered. Text becomes pixels.
