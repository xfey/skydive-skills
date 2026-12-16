---
name: bambu-studio-slice-estimates
title: "Time and filament estimates by plate"
description: "Compare path costs and separate model material, flushing and tower overhead."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Slice plate", "Preview", "Slicing Result", "Line Type", "Flushed", "Tower"]
sources:
  - title: "Bambu Lab Wiki · View slicing information"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/view-slicing-information"
  - title: "Bambu Lab Wiki · Reduce Waste during Filament Change"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Time and filament estimates by plate

**Slice plate → Preview → Slicing Result**. Expand the estimates and keep the printer, plate and filament set fixed for comparisons.

- Under **Line Type**, compare duration and percentage for walls, solid surfaces, support and infill. A small change to the largest time share may dominate total savings.

- Read filament length and mass per material. In multicolor jobs separate **Flushed** and **Tower** from material used on geometry. Use **Total** to size the spool requirement.

![Model + flush + tower / Reduced transitions](./assets/controls.svg)

- Compare **Model printing time** with **Total time** to account for preparation and timelapse. Repeated material changes can dominate short layers.

- Use **Slice all** and **Statistics of All Plates** when available. Check per-plate totals separately for scheduling, since each plate needs its own start.
