---
name: bambu-studio-retraction
title: "Retraction overrides and Z hop"
description: "Set filament pullback, travel threshold and nozzle lift independently."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Filament settings", "Setting Overrides", "Retraction", "Length", "Retraction Speed"]
sources:
  - title: "Bambu Lab Wiki · Retraction"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/retraction"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Retraction overrides and Z hop

**Prepare → Filament → edit icon → Filament settings → Setting Overrides → Retraction**. Check a field to override its printer extruder value for this material. Clear it to inherit again.

- **Length** sets how many mm of filament pull back before travel. Too little can leave strings and too much can delay the restart.

- **Retraction Speed** and **Deretraction Speed** control withdrawal and return. **Travel distance threshold** suppresses retractions on short moves.

![Normal · lift first / Slope · lift in motion](./assets/controls.svg)

- **Z hop when retract** lifts the nozzle in mm. **Z Hop Type → Normal** lifts vertically, **Slope** combines lift with travel, and **Spiral** rises along a curved path.

- Set Z bounds to restrict lift to a height band. **Wipe while retracting** moves along the previous path during withdrawal. Compare travel paths and restart marks.
