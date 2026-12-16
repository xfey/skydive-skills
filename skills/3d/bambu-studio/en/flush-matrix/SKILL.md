---
name: bambu-studio-flush-matrix
title: "Directional flushing volumes and multiplier"
description: "Read each source-to-destination transition and scale calculated purge volumes."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Flushing volumes", "from", "to", "Re-calculate", "Auto calculate flush volumes"]
sources:
  - title: "Bambu Lab Wiki · Reduce Waste during Filament Change"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · WipeTowerDialog.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/WipeTowerDialog.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Directional flushing volumes and multiplier

**Prepare → Filament → Flushing volumes** opens the matrix for a multi-filament project. Set the actual spool colors and material presets before calculation.

- Read **from** the outgoing row **to** the incoming column in mm³. The reverse switch uses a different cell. A same-material color change from black to white often needs more purge.

- Use **Re-calculate** for an automatic estimate. **Auto calculate flush volumes** in Preferences can replace manual values after changes to filament colors.

![Dark → light / Light → dark](./assets/controls.svg)

- **Multiplier** scales the table. A 400 mm³ cell at 0.8 requests 320 mm³ before applicable limits. Adjust just one cell when only one direction bleeds.

- Reslice and compare **Flushed** with the number of switches. Keep extra margin between dissimilar polymers, where residual material can weaken a layer even without visible tint.
