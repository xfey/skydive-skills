---
name: bambu-studio-layer-profile
title: "Layer height and extrusion width"
description: "Separate vertical sampling from the width of each type of extrusion."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Layer height", "Initial layer height", "Line width", "Default", "Initial layer"]
sources:
  - title: "Bambu Lab Wiki · Layer height"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/layer-height"
  - title: "Bambu Lab Wiki · Line width"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/line-width"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Layer height and extrusion width

**Prepare → Process → Quality → Layer height** sets the normal Z increment in mm. Pick a value within the selected nozzle profile’s limits.

- At a constant 0.20 mm, 10 mm takes about 50 layers. Halving the height doubles that count and reduces stair steps on shallow slopes.

- **Initial layer height** controls the first pass separately. A thicker starting layer can accommodate small bed variations even with fine upper layers.

![0.20 mm · Z / 0.40 mm · XY](./assets/controls.svg)

- Under **Line width**, set **Default** and inspect overrides for **Initial layer**, **Outer wall** and **Top surface**. Width controls the bead footprint across a path.

- Wider lines increase required flow at the same height and speed. Narrower outer lines can fit finer details. Slice a thin section to see which paths survive.
