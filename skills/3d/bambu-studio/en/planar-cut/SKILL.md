---
name: bambu-studio-planar-cut
title: "Planar cut and output orientation"
description: "Position the plane, retain selected sides and choose separate objects or registered parts."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cut", "Mode", "Planar", "Height", "Movement", "Shift"]
sources:
  - title: "Bambu Lab Wiki · Cut Tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/cut-tool"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Planar cut and output orientation

**Prepare → Cut → Mode → Planar** (**C** on macOS, Windows and Linux). Drag the plane or enter **Height** for a horizontal cut at an absolute Z. **Movement** gives a relative offset and resets to zero after each adjustment.

- Drag a rotation handle to tilt. **Shift** and left-drag draws a cutting line in the view with the plane perpendicular to the screen.

- Under **After cut**, check A and B independently. With several fragments, right-click a fragment to reassign it to the opposite group.

![Cut plane / Place on cut](./assets/controls.svg)

- For separate objects, leave **Cut to parts** clear. Choose **Keep orientation** or **Place on cut** on each side to set its bed contact.

- Enable **Cut to parts** to keep both regions aligned under one parent for different filaments. Choose **Perform cut** to create the result.
