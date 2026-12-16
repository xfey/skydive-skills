---
name: bambu-studio-arrange
title: "Auto-arrange scope, spacing and rotation"
description: "Pack one plate or redistribute unlocked objects while controlling separation."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Arrange all objects", "Shift+A", "Arrange objects on selected plates", "Arrange options", "Spacing", "Auto rotate for arrangement"]
sources:
  - title: "Bambu Lab Wiki · How to Arrange 3D Models in Bambu Studio"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/auto-arranging"
  - title: "BambuStudio · GLCanvas3D.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/GLCanvas3D.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Auto-arrange scope, spacing and rotation

**Prepare → Arrange all objects** (**A** on macOS, Windows and Linux) repacks unlocked plates. Studio may add or remove plates to fit the result.

- Press **Shift+A** for **Arrange objects on selected plates** or click the arrange icon beside a plate. Overflow may land outside that plate.

- Open **Arrange options** from the toolbar control. **Spacing** is the gap between footprints in mm. Zero requests automatic spacing.

![Shift+A · one plate / A · all unlocked](./assets/controls.svg)

- **Auto rotate for arrangement** permits rotation in the bed plane. Disable it when a seam or face must keep its direction relative to the printer.

- Orient first, then arrange. Changing the face on the bed changes both packing and the space needed by brims or supports.
