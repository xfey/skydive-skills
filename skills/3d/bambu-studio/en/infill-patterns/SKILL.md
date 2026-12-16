---
name: bambu-studio-infill-patterns
title: "Sparse infill density and pattern geometry"
description: "Compare continuous, crossing and branching paths under a solid roof."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Strength", "Sparse infill", "Sparse infill density", "Sparse infill pattern", "Rectilinear", "Cubic"]
sources:
  - title: "Bambu Lab Wiki · Slicing Parameter Table"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter-table"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Sparse infill density and pattern geometry

**Prepare → Process → Strength → Sparse infill**. Increase **Sparse infill density** to shorten unsupported spans inside the shell. At 0% a roof may bridge the entire cavity.

- Under **Sparse infill pattern**, **Rectilinear** lays parallel runs that change direction between layers. **Cubic** builds an angled three-dimensional lattice.

- **Gyroid** uses undulating paths that change with Z without crossing on the same layer. **Cross Hatch** interlaces paths across successive layers.

![Gyroid · section / Lightning · roof support](./assets/controls.svg)

- **Lightning** branches toward ceilings and leaves large voids below. Choose it for roof support where distributed internal reinforcement is unnecessary.

- In **Preview → Line Type**, hide outer paths and step through several layers. Compare predicted time, mass and first solid layer spans at equal density.
