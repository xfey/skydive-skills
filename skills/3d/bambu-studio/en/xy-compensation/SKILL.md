---
name: bambu-studio-xy-compensation
title: "Hole, contour and elephant foot compensation"
description: "Correct measured radial errors separately from first-layer spread."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Precision", "X-Y hole compensation", "X-Y contour compensation", "Elephant foot compensation", "Preview"]
sources:
  - title: "Bambu Lab Wiki · XY Hole / Contour compensation"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/xy-hole-contour-compensation"
  - title: "Bambu Lab Wiki · Elephant foot compensation"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/elephant-foot"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Hole, contour and elephant foot compensation

**Prepare → Process → Quality → Precision**. Measure the hole and outside dimension above the first layer to separate general error from a flared base.

- Positive **X-Y hole compensation** enlarges internal openings. For a 9.8 mm vertical bore targeting 10.0 mm, try (10.0 − 9.8) ÷ 2 = +0.10 mm.

- Positive **X-Y contour compensation** expands outside edges. For a width 0.2 mm too large, try −0.10 mm per side. These offsets do not scale Z.

![Larger opening / First-layer inset](./assets/controls.svg)

- For spread confined to the base, **Elephant foot compensation** insets the first layer. Excess inset can remove narrow contact areas.

- Compare the first and later outlines in **Preview**, then remeasure the cooled print. Horizontal bores also depend on overhang sag and layer height.
