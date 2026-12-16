---
name: bambu-studio-scale-size
title: "Uniform scale, axis ratios and exact size"
description: "Set a bounding dimension in millimetres or rescale independent axes by percentage."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Scale", "Size", "uniform scale"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio Toolbar"
    url: "https://wiki.bambulab.com/en/bambu-studio/skills"
  - title: "BambuStudio · GizmoObjectManipulation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GizmoObjectManipulation.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Uniform scale, axis ratios and exact size

**Prepare → Scale** (**S**, same on Windows/Linux). Select the parent to resize the whole assembly or a child to resize only that part.

- Read **Size** in mm and **Scale** in %. With **uniform scale** locked, changing one dimension scales the other two by the same factor.

- For an original width of 40 mm and a target of 60 mm, enter 60 in X size or 150% relative to the original. For a model already scaled, use the target size directly to avoid compounding ratios.

![150% · linked / 150% · X only](./assets/controls.svg)

- Unlock for independent X, Y and Z changes. Stretching only X transforms a round hole in XY into an ellipse.

- Axis-aligned size can change with rotation. Set the intended coordinate frame before using a bounding dimension as a fit measurement.
