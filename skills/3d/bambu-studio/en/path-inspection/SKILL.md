---
name: bambu-studio-path-inspection
title: "Line types, floating regions and thin features"
description: "Separate travel moves from printed paths and trace missing support one layer down."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Preview", "Color Scheme", "Line Type", "Outer wall", "Inner wall", "Sparse infill"]
sources:
  - title: "Bambu Lab Wiki · View slicing information"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Line types, floating regions and thin features

**Preview → Color Scheme → Line Type**. Toggle legend entries to isolate **Outer wall**, **Inner wall**, **Sparse infill**, **Bridge** and **Support interface**.

- Enable **Travel** to see moves without deposition. Scrub the horizontal slider to distinguish a travel crossing an opening from an actual extruded bridge.

- For a **floating regions** warning find the first appearance of the island. Step down once. A bridge needs anchors, while an isolated start needs preceding material or support.

![Anchored bridge / Floating island](./assets/controls.svg)

- Inspect **Overhang wall** beside the previous outline and reveal support paths below. Reorient or paint an enforcer where an underside starts in air.

- If a thin fin disappears, switch to **Line Width**. Compare Arachne with Classic thin-wall detection after reslicing. No path means the feature will be absent.
