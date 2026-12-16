---
name: bambu-studio-flush-options
title: "Flush into infill, supports or a selected object"
description: "Redirect transition material to usable paths and estimate what remains as waste."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Flush options", "Flush into objects' infill", "Flush into objects' support", "Objects", "Flush into this object"]
sources:
  - title: "Bambu Lab Wiki · Reduce Waste during Filament Change"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Flush into infill, supports or a selected object

**Prepare → Process → Global → Others → Flush options**. These controls reuse some transition extrusion on layers that already have suitable paths.

- **Flush into objects' infill** hides mixed colors inside a model. Thin or translucent walls may show a dark core. More walls can improve opacity.

- **Flush into objects' support** uses eligible support paths. Avoid mixing materials where support strength or a clean release interface matters.

![Hidden infill / Sacrificial object](./assets/controls.svg)

- Switch to **Objects**, select a color-tolerant part’s parent and enable **Flush into this object** in its flush options. Exterior colors can vary through the height.

- A short recipient cannot absorb changes above its top. Compare total filament and flushed mass after slicing. Extra recipient layers may consume fresh filament.
