---
name: bambu-studio-brim-ears
title: "Outer, inner and mouse-ear brims"
description: "Extend adhesion around a perimeter or add removable pads to selected corners."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Brim type", "Auto", "No-brim", "Outer brim only", "Inner brim only"]
sources:
  - title: "Bambu Lab Wiki · Brim"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/auto-brim"
  - title: "Bambu Lab Wiki · Brim Ears"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/brim-ears"
  - title: "BambuStudio · GLGizmoBrimEars.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoBrimEars.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Outer, inner and mouse-ear brims

**Prepare → Process → Others → Brim type**. **Auto** selects coverage from geometry and material. **No-brim** removes the surrounding flange.

- **Outer brim only** expands outward. **Inner brim only** adds lines inside first-layer holes. **Outer and inner brim** covers both and can crowd small openings.

- Increase **Brim width** for more contact. A larger **Brim-object gap** makes separation easier but reduces the hold on a lifting edge.

![Outer brim / Brim Ears](./assets/controls.svg)

- For mouse ears set **Painted**, select the model → **Brim Ears** (**E** on all platforms). Set **Head diameter**, left-click corners to add discs and right-click to delete.

- **Auto-generate points** targets corners below **Max angle**. Increasing **Detection radius** simplifies the contour and usually reduces the count. Check first-layer contact.
