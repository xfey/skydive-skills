---
name: indesign-autoflow
title: "Manual flow, semi-autoflow and fixed-page autoflow"
description: "Use placement modifiers to decide who draws the next frame and whether more pages may be added."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Place", "Loaded Text Cursor", "Autoflow", "Fixed-page Autoflow"]
sources:
  - title: "Import text files"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/import-text-files.html"
  - title: "Thread text frames"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
  - title: "Set up smart text reflow"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-import-text/set-up-smart-text-reflow.html"
---

# Manual flow, semi-autoflow and fixed-page autoflow

Flow modifiers act on the loaded text cursor when placing text. Smart Text Reflow controls later edits separately.

1. **Manual.** Deselect frames and choose `File > Place` with `⌘D` (`Ctrl+D`). Load a text file. Click in a column to fit its width or drag a specific rectangle. Click the red plus to load the remainder.

2. **Semi-autoflow.** Hold `⌥` (`Alt`) while clicking. The cursor reloads any remaining text automatically. Continue choosing each frame location, holding the modifier for each placement.

![Autoflow · Shift · adds pages · Fixed-page autoflow · Option / Alt + Shift · stops at last page](./assets/autoflow.svg)

3. **Autoflow.** `⇧+Click` (`Shift+Click`) in a starting column. InDesign creates and threads frames, adding pages until the text fits. Starting in a threaded frame uses its existing flow first.

4. **Fixed-page autoflow.** `⌥⇧+Click` (`Alt+Shift+Click`) fills available pages without adding more. A red plus on the last frame means the remaining text still belongs to the story.
