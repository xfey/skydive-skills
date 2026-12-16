---
name: acrobat-combine-files
title: "Combine files, page ranges and PDF Portfolios"
description: "Control page order, automatic bookmarks and whether each source remains a separate component."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Combine files", "Bookmarks", "PDF Portfolio"]
sources:
  - title: "Combine files into one PDF"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/combine-files/combine-files.html"
  - title: "Rearrange or resize combined files"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/combine-files/rearrange-combined-files.html"
---

# Combine files, page ranges and PDF Portfolios

Control page order, automatic bookmarks and whether each source remains a separate component.

1. Open `File > Combine files` (Windows `Menu > Combine files`) or `All tools > Combine files`. Check which open documents were added automatically. Drag files in or use **Add Folders**.

2. Order whole files by dragging tiles. Hover and expand a multipage tile, select the unwanted range with Shift and remove it from the queue. Drag individual pages across the remaining thumbnails.

![Expand files → A1 A2 · B1 · Single PDF → A1 → B1 · Portfolio → A.pdf + B.xlsx](./assets/combine-files.svg)

3. Under **Options**, enable **Always add bookmarks to Adobe PDF** for source boundaries. Leave **Save as PDF Portfolio** clear for continuous pages. **Continue combining if an error occurs** can silently leave gaps in the sequence.

4. For separate components select **Save as PDF Portfolio**. Leave **Convert all files to PDF when creating a portfolio** off to keep native formats. Before **Combine**, clear **Always delete source files after combining** to keep the originals. These options persist.
