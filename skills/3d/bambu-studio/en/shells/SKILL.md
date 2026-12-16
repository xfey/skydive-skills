---
name: bambu-studio-shells
title: "Wall loops and solid shell thickness"
description: "Size perimeter bands and maintain a minimum roof or floor thickness."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Strength", "Walls", "Wall loops", "Top/bottom shells", "Top shell layers", "Bottom shell layers"]
sources:
  - title: "Bambu Lab Wiki · Strength Advanced Setting - Bambu Studio"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/strength-advance-settings"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Wall loops and solid shell thickness

**Prepare → Process → Strength → Walls → Wall loops** sets the requested number of perimeters. More loops reinforce sides and reduce interior infill space.

- Three 0.42 mm lines suggest roughly 1.26 mm of wall. Overlap, width variation and narrow geometry make this a planning estimate.

- Open **Top/bottom shells**. **Top shell layers** closes sparse infill. **Bottom shell layers** builds the solid floor. Set counts independently.

![Wall loops · plan / Shells · section](./assets/controls.svg)

- At 0.20 mm, four regular layers make 0.80 mm. A larger **Top shell thickness** minimum can force extra layers, especially in fine Z bands.

- Slice a section and step down from the top until sparse infill appears. For a sagging roof compare adding solid layers with shortening unsupported spans below.
