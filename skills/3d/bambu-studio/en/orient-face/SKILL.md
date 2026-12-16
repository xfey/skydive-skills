---
name: bambu-studio-orient-face
title: "Auto orientation and Lay on face"
description: "Compare automatic orientation with placing a specific planar face on the bed."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Auto orient", "Lay on face", "Rotate"]
sources:
  - title: "Bambu Lab Wiki · Lay on Face"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/lay-on-face"
  - title: "Bambu Lab Wiki · Auto Orientation"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/auto-orientation"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Auto orientation and Lay on face

**Prepare → Auto orient** estimates a printable pose. Use the icon beside one plate to limit the operation to that plate.

- Select a model and press **F** (**Lay on face**, same on Windows/Linux). Hover over the highlighted candidate planes and click the one to put down.

- The chosen face becomes parallel to the bed. On a faceted curve a small triangle gives little first-layer contact even if the pose looks upright.

![Small contact / F · broad face down](./assets/controls.svg)

- Use **Rotate** (**R**) around Z to change the heading without lifting that face. Arrange again after changing the footprint.

- Slice both orientations and compare first-layer islands, supported undersides and the direction of load across layer bonds.
