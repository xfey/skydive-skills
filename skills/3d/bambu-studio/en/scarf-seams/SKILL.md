---
name: bambu-studio-scarf-seams
title: "Scarf seam ramps and corner selection"
description: "Set the material ramp and let the process decide where to use it."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Filament settings", "Filament scarf seam settings", "Scarf seam type", "Contour", "Contour and hole"]
sources:
  - title: "Bambu Lab Wiki · Seam settings"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/Seam"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Scarf seam ramps and corner selection

**Prepare → Filament → edit icon → Filament settings → Filament → Filament scarf seam settings**. On supported profiles, choose **Scarf seam type** for this material.

- Use **Contour** to target exterior loops or **Contour and hole** to include inner boundaries. A scarf spreads the joint over overlapping ramped passes.

- **Scarf start height** sets the initial ramp height. **Scarf length** spreads the transition along the loop. A zero length disables the effect.

![Abrupt start / Overlapping ramps](./assets/controls.svg)

- In **Process → Quality → Seam**, **Smart scarf seam application** reserves ramps for smooth stretches where sharp corners cannot hide an ordinary seam.

- **Scarf steps** controls ramp subdivision. Check the selected loop with the horizontal Preview slider to distinguish a ramp from ordinary seam relocation.
