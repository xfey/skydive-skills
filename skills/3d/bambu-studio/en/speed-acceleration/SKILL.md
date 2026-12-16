---
name: bambu-studio-speed-acceleration
title: "Feature speeds and acceleration limits"
description: "Set wall and travel targets and understand speed loss on short segments."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Speed", "Other layers speed", "Initial layer speed", "Outer wall", "Inner wall", "Top surface"]
sources:
  - title: "Bambu Lab Wiki · Setting Guide of Slicing Parameters"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/how-to-set-slicing-parameters"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Feature speeds and acceleration limits

**Prepare → Process → Speed → Other layers speed** sets speeds in mm/s by feature. **Initial layer speed** separately controls contact with the bed.

- Lower **Outer wall** for visible surfaces while keeping **Inner wall** faster. **Top surface** and **Sparse infill** have independent targets.

- **Travel speed** governs non-extruding moves. In **Acceleration**, set **Normal printing** and feature overrides in mm/s². Lower outer acceleration softens sudden direction changes.

![Long run · cruise / Short run · peak](./assets/controls.svg)

- From rest, reaching 200 mm/s at 2,000 mm/s² takes 10 mm before braking. Short strokes may never reach the requested speed.

- Use **Preview → Speed** for sliced targets. Cooling, maximum volumetric speed and machine motion limits can all reduce real speed.
