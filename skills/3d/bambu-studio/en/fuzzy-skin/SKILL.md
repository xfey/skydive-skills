---
name: bambu-studio-fuzzy-skin
title: "Fuzzy skin texture and dimensional limits"
description: "Restrict surface noise to selected outlines and control the scale of texture."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Special mode", "Fuzzy Skin", "Contour", "Contour and hole", "All walls"]
sources:
  - title: "Bambu Lab Wiki · Fuzzy Skin in Bambu Studio"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/fuzzy-skin"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Fuzzy skin texture and dimensional limits

**Prepare → Process → Others → Special mode → Fuzzy Skin** perturbs perimeter paths during slicing. The source mesh stays smooth.

- **Contour** textures outside edges. **Contour and hole** also changes bores, which can tighten a sliding fit. **All walls** extends the effect inward.

- **Fuzzy skin point distance** sets the typical spacing of perturbations. Smaller spacing gives more frequent changes and more short moves.

![Contour / Contour and hole](./assets/controls.svg)

- **Fuzzy skin thickness** controls displacement. Start with a small fraction of the wall width so details and narrow clearances remain usable.

- Use **Objects** to limit the effect to a selected part. Zoom into an outer wall and an internal hole in **Preview** to compare texture coverage.
