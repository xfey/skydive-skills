---
name: bambu-studio-temperatures
title: "Nozzle and bed temperatures by layer"
description: "Edit the active surface row and distinguish recommendations from actual targets."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Filament settings", "Print temperature", "Recommended nozzle temperature", "Nozzle", "Initial layer"]
sources:
  - title: "Bambu Lab Wiki · How to Create Custom Preset"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/preset"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Nozzle and bed temperatures by layer

**Prepare → Filament → edit icon → Filament settings → Filament → Print temperature**. Open the numbered material actually assigned to the part.

- **Recommended nozzle temperature** describes a range. Set the active targets on the **Nozzle** row under **Initial layer** and **Other layers** in °C.

- Adjust the first-layer value for initial wetting and the later value for steady flow and bonding. Keep both within the material’s usable range.

![Nozzle · first to later / Bed · first to later](./assets/controls.svg)

- For bed heat find the row matching **Bed type**. A different row has no effect on that sheet. A zero for an unsupported combination means choose a compatible surface.

- Save a named preset and reslice. Inspect **Preview → Temperature** for nozzle targets and **Device** for measured nozzle and bed readings during printing.
