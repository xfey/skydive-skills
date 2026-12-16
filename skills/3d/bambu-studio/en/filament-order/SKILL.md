---
name: bambu-studio-filament-order
title: "Filament order by layer range"
description: "Set first-layer priority and change color order within selected later intervals."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["plate gear", "Plate Settings", "First layer filament sequence", "Auto", "Customize", "Other layers filament sequence"]
sources:
  - title: "Bambu Lab Wiki · Set the filament printing sequence for different layers"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/filament-sequence-for-different-layers"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Filament order by layer range

**Prepare → plate gear → Plate Settings → First layer filament sequence**. Use this for colors already assigned to geometry on the same plate.

- Switch **Auto** to **Customize** and drag the swatches into printing order. Put the material for a critical first-layer outline first if it needs an unobstructed start.

- Open **Other layers filament sequence** to set later intervals. Enter a starting and ending layer, then reorder the colors for that interval.

![Layer 1 · A then B / Layers 2–8 · B then A](./assets/controls.svg)

- Uncovered layers follow the automatic strategy. A material absent from a layer has no paths to reorder. Use painting to change coverage.

- In **Preview → Filament**, drag the bottom slider across the first and last layers of the interval. Compare the change count and flushed volume with Auto.
