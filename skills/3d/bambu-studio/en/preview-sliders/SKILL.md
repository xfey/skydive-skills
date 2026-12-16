---
name: bambu-studio-preview-sliders
title: "Layer isolation and toolpath playback"
description: "Use the vertical layer window and horizontal move slider to locate a specific extrusion."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Slice plate", "Preview", "Slice all", "Jump to Layer"]
sources:
  - title: "Bambu Lab Wiki · View slicing information"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · IMSlider.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/IMSlider.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Layer isolation and toolpath playback

**Prepare → Slice plate → Preview**. Select the desired plate after **Slice all**. The right-hand vertical bar follows the sliced layers from the bed upward.

- Drag the top handle down to expose a buried cross-section. Raise the lower handle to hide earlier layers and isolate an interval.

- Right-click **+ → Jump to Layer** for a specific number. Click the single-layer icon at bottom right and step through neighboring layers. Read both layer number and Z height when layer thickness varies.

![Vertical · layer range / Horizontal · moves](./assets/controls.svg)

- Drag the bottom horizontal slider to reveal the order of moves on the active layer. Stop just before a gap to see where extrusion ends and travel begins.

- Toggle single-layer view off and reopen the full vertical range for context. After edits in **Prepare**, reslice to refresh both sliders.
