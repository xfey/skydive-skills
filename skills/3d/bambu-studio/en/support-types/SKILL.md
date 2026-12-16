---
name: bambu-studio-support-types
title: "Normal or tree supports and automatic detection"
description: "Choose support geometry, overhang threshold and allowed contact origins."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Support", "Enable support", "Type", "normal(auto)", "tree(auto)", "Threshold angle"]
sources:
  - title: "Bambu Lab Wiki · Support"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Normal or tree supports and automatic detection

**Prepare → Process → Support → Enable support → Type**. **normal(auto)** builds regions below detected overhangs. **tree(auto)** routes branches to contact points.

- Choose normal for broad flat ceilings or tree for scattered islands and curved surfaces. Inspect access for removing material inside recesses.

- **Threshold angle** measures the slope above horizontal. A 25° downward-facing slope qualifies at 30°. Increasing the threshold generally catches more faces.

![Normal · grid / Tree · branches](./assets/controls.svg)

- **normal(manual)** and **tree(manual)** rely on enforcers such as painted regions. In auto modes paint can add or block contacts alongside detection.

- **On build plate only** excludes origins on model surfaces. Slice and inspect cavities where no route from the bed can reach the overhang.
