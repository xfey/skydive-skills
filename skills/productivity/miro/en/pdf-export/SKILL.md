---
name: miro-pdf-export
title: "PDF page order, raster size and vector quality"
description: "Choose frame pages or a single sheet and keep embedded links clickable in a vector PDF."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["PDF", "One frame per page", "Small file (raster)", "Best quality (vector)"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Frames"
    url: "https://help.miro.com/hc/en-us/articles/360018261813-Frames"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# PDF page order, raster size and vector quality

Choose frame pages or a single sheet and keep embedded links clickable in a vector PDF.

1. Open `Frames and layers → Frames`. Drag frame entries into page order. Use `F` to frame unbounded content. Each exported frame becomes a page.

2. For the complete deck use `Main menu → Board → Export → Save as PDF`. For a subset `Shift`+click frame titles or marquee → `Filter → Frames`, then `… → Export as PDF`.

3. Choose `Small file size` for a rasterized, compact document. Embedded links are inactive. `Best quality` uses vector output for scalable board objects and clickable links.

![One frame per page · Small file (raster) · Best quality (vector)](./assets/diagram.svg)

4. For one sheet on a supported plan select everything with `⌘A` (`Ctrl+A`) → `… → Create frame`. Select that frame → `… → Export as image` and choose vector PDF.

5. Click `Export`. Free teams lack watermark-free high resolution. Uploaded bitmaps retain their source limits even inside a vector PDF, and comments are omitted.
