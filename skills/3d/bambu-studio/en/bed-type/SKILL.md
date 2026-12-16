---
name: bambu-studio-bed-type
title: "Build plate type and temperature lookup"
description: "Match the working surface to the filament temperature row and per-plate override."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Printer", "Bed type", "Cool Plate", "Engineering Plate", "Bambu Cool Plate SuperTack", "Textured PEI Plate"]
sources:
  - title: "Bambu Lab Wiki · Introduction to Bambu Lab Build Plates"
    url: "https://wiki.bambulab.com/en/filament-acc/acc/plates"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Build plate type and temperature lookup

**Prepare → Printer → Bed type** selects the surface for slicing. Match the side facing the nozzle, especially on a reversible plate.

- **Cool Plate** and **Engineering Plate** use separate temperature entries. A **Bambu Cool Plate SuperTack** also has its own entry on supported printers.

- Choose **Textured PEI Plate** for the textured coating or **Smooth PEI Plate / High Temp Plate** for the matching smooth sheet. The surface imprint transfers to the bottom.

![Smooth face / Textured face](./assets/controls.svg)

- Open the filament preset and read the selected row for the initial and remaining layers. A zero in an unsupported plate row is a compatibility warning.

- Check **Plate Settings** on an individual plate. **Same as Global Plate Type** restores inheritance when the project previously used a different sheet.
