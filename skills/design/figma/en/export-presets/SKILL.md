---
name: figma-export-presets
title: "Batch export configurations for PNG, SVG and PDF"
description: "Combine output scales, suffixes, vector options and frame bounds in reusable export settings."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [export presets, SVG, PNG, PDF, batch export]
sources:
  - title: "Export static designs from Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040028114-Export-static-designs-from-Figma"
  - title: "Export formats and settings for static designs"
    url: "https://help.figma.com/hc/en-us/articles/13402894554519-Export-formats-and-settings-for-static-designs"
  - title: "用了两年figma，总结的这几个小技巧让我的效率提升一大截！ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5572215.html"
---

# Batch export configurations for PNG, SVG and PDF

Exporting a frame preserves its padding. Exporting a path uses its own bounds. A **Slice** defines an independent export rectangle.

- Select the layers and use **Export → +** for each configuration. Slashes in layer names create subfolders. Clear **Fill → Show in exports** to omit a frame’s background.

- **PNG** multiplies the source dimensions by the scale. Use **1x**, **2x**, **3x** with distinct **Suffix** values such as an empty suffix, **@2x** and **@3x**.

- Add **SVG**. Open its options and enable **Outline text** for font-independent lettering. Use **Include “id” attribute** if code targets named elements.

![One source frame with multiple PNG scales and separate SVG and PDF outputs](./assets/export-presets.svg)

- Add **PDF** for a fixed-size asset. Figma exports PDFs at **1x** only. Select one frame to use **Preview** and inspect its padding.

- Open **File → Export** with **Cmd+Shift+E** (Windows **Ctrl+Shift+E**). The same dialog opens from **Export** in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Review configured assets on this page, uncheck unrelated rows and click **Export**.
