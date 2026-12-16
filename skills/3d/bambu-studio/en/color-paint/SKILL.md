---
name: bambu-studio-color-paint
title: "Color brushes, facets and edge-aware fill"
description: "Paint visible or hidden facets, fill connected faces and clean gaps."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Color Painting", "1–9", "Circle", "Sphere", "Triangle", "Fill"]
sources:
  - title: "Bambu Lab Wiki · Color Painting Tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/color-painting-tool"
  - title: "BambuStudio · GLGizmoMmuSegmentation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMmuSegmentation.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Color brushes, facets and edge-aware fill

Add project filaments in **Prepare**, select one object → **Color Painting** (**N** on all platforms). Press **1–9** to pick a filament and left-drag to paint.

- **Circle** colors visible facets. **Sphere** reaches all surfaces inside the brush volume. **Triangle** picks individual mesh facets for precise border cleanup.

- **Fill** follows connected facets of the same color. Enable **Edge detection** and lower **Smart fill angle** to stop propagation at less pronounced creases.

![Triangle / Fill · edge detection](./assets/controls.svg)

- **Height Range** colors a Z band across disconnected surfaces too. Set the bottom and height, then rotate to inspect the far side.

- **Shift + left** erases paint. **Gap Fill** removes tiny isolated patches. Reslice and check **Preview → Filament** for thin stripes lost to extrusion width.
