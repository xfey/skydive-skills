---
name: bambu-studio-text-shape
title: "Raised, engraved and flush text"
description: "Control font, surface wrap and how glyphs intersect a model."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Text shape", "Input text", "Font size", "Text Gap", "Angle", "Mode"]
sources:
  - title: "Bambu Lab Wiki · Text Shape"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/3d-text"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Raised, engraved and flush text

Select a model in **Prepare → Text shape** (**T** on each platform). Enter **Input text**, choose a font and drag the lettering onto the target face.

- Set **Font size**, **Text Gap** and **Angle**. Leave enough space for at least one sliced line in thin strokes and open counters inside letters.

- **Mode → Not surround** keeps a plane. **Surround surface** follows curvature. Inspect the ends of long text for gaps or distortion.

![Part · raised / Cut · engraved](./assets/controls.svg)

- Choose **Operation → Part** to raise the letters. Use **Thickness** for relief and **Embedded depth** for overlap. **Cut** removes the intersecting volume for engraving.

- For flush lettering choose **Modifier**, intersect the outer skin and assign its row another filament by number. Inspect the colored paths in **Preview**.
