---
name: bambu-studio-modifiers
title: "Local infill, wall and speed modifiers"
description: "Override process values inside an overlap or across a band of heights."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Add modifier", "Cube", "Objects", "Strength", "Sparse infill density", "Wall loops"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio Modifier Operation Guide"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/modifier"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Local infill, wall and speed modifiers

**Prepare → right-click object → Add modifier → Cube**. Select the modifier row under **Process → Objects**. Scale and move it through the target volume.

- Under **Strength**, raise **Sparse infill density** from a global 15% to 40% locally, for example. Only the overlap receives the denser paths.

- Set **Wall loops** on the modifier for extra perimeters or reduce **Outer wall** under **Speed** where it crosses the skin. The modifier adds no solid of its own.

![Volume intersection / Height range](./assets/controls.svg)

- For a whole Z band use **right-click → Height range Modifier → Range** on the parent. Enter lower and upper heights in mm and edit the new range row.

- Slice and compare **Line Type** across the boundary for perimeters and infill. Switch to **Speed** to see whether another limit already caps the move.
