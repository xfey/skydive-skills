---
name: bambu-studio-volumetric-speed
title: "Maximum volumetric speed and feed limits"
description: "Estimate achievable linear speed from bead size and the material flow ceiling."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Filament settings", "Volumetric speed limitation", "Max volumetric speed", "mm³/s", "Preview"]
sources:
  - title: "Bambu Lab Wiki · Setting Guide of Slicing Parameters"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/how-to-set-slicing-parameters"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · CalibrationWizardPresetPage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardPresetPage.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Maximum volumetric speed and feed limits

**Prepare → Filament → edit icon → Filament settings → Filament → Volumetric speed limitation → Max volumetric speed**. This is a material throughput limit in **mm³/s**, distinct from wall speed in mm/s.

- Estimate volume per second as line width × layer height × linear speed. This rectangular approximation ignores rounded bead edges and local extrusion adjustments.

- At 0.45 × 0.20 mm and 200 mm/s, demand is about 18 mm³/s. A 12 mm³/s limit implies roughly 133 mm/s at that cross-section.

![Requested flow / Capped flow](./assets/controls.svg)

- Compare **Preview → Flow** with **Speed** along long infill runs. A flow plateau with slower wide lines points to the material limit.

- On supported builds **Calibration → Max Volumetric Speed** offers a stepped test. Save a value below the onset of under-extrusion for that filament, temperature and nozzle.
