---
name: bambu-studio-wall-order
title: "Wall order and overhang anchoring"
description: "Choose which perimeter prints first and where the outside line finds support."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Order of walls", "Strength", "Wall loops", "inner/outer", "outer/inner"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio advanced quality settings"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/quality-advance-settings"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Wall order and overhang anchoring

**Prepare → Process → Quality → Advanced → Order of walls** changes the sequence within a layer. Set **Strength → Wall loops** separately.

- **inner/outer** lays inside perimeters first. The outer line can adhere sideways to its neighbor where a slope projects past the previous layer.

- **outer/inner** sets the outside boundary before the inner lines can push it outward. Compare it on vertical dimensions and unsupported ledges separately.

![Inner first / Outer first](./assets/controls.svg)

- With at least three loops, **inner wall/outer wall/inner wall** places an inner path before the outer one and fills remaining space afterward.

- In **Preview**, isolate a layer and drag the lower toolpath slider. Follow the first perimeter laid near the overhang and its contact with prior material.
