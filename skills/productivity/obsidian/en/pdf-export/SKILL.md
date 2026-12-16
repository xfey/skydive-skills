---
name: obsidian-pdf-export
title: "PDF page geometry, title and print styles"
description: "Control paper size, margins and scaling and apply CSS only to printed pages."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Export to PDF...", "Page size", "Margin", "Downscale percent"]
sources:
  - title: "Obsidian Help · PDFs"
    url: "https://help.obsidian.md/pdf"
  - title: "Obsidian Help · CSS snippets"
    url: "https://help.obsidian.md/snippets"
---

# PDF page geometry, title and print styles

Desktop PDF export renders the active note with light styling. Print rules can change the exported layout independently of the editor.

1. Open `More options > Export to PDF...` or press `⌘P` (`Ctrl+P`) and run **Export to PDF...**. Turn off **Include file name as title** when the body already contains the title.

2. Choose **Page size** from A3, A4, A5, Legal, Letter or Tabloid. Enable **Landscape** to give wide tables more horizontal room.

![Page margins and orientation](./assets/pdf-export.svg)

3. **Margin** offers **Default**, **Minimal** and **None**. **Downscale percent** at 100 keeps full size. Lower it to fit more per page, then select **Export to PDF** and a destination.

4. For a new page before each level-two heading, save `@media print { h2 { break-before: page; } }` in a `.css` file under `.obsidian/snippets/`. Reload and enable it under `Settings > Appearance > CSS snippets` before exporting.
