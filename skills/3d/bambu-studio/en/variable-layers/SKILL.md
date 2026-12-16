---
name: bambu-studio-variable-layers
title: "Adaptive layer height and Z curve editing"
description: "Concentrate thin layers on slopes, brush a height band and smooth transitions."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Variable layer height", "Quality / Speed", "Adaptive", "Shift + left", "Shift + right", "Radius"]
sources:
  - title: "Bambu Lab Wiki · Variable Layer Height"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/adaptive-layer-height"
  - title: "BambuStudio · GLCanvas3D.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/GLCanvas3D.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Adaptive layer height and Z curve editing

Select a model in **Prepare → Variable layer height**. The vertical strip on the right follows model Z. Each height on the strip stores a local layer thickness.

- Move **Quality / Speed** toward quality for finer sampling and click **Adaptive**. Steep walls usually tolerate thicker layers than shallow slopes.

- Brush the strip with the left button to add detail or the right to increase layer height. Work over a short Z interval for a local correction.

![Adaptive steps / Smoothed profile](./assets/controls.svg)

- **Shift + left** resets the brushed band to base height. **Shift + right** smooths locally. Set **Radius** and click **Smooth** for broader smoothing and use **Keep min** to protect fine regions.

- Slice and read successive Z values in **Preview**. If a prime tower requires synchronized layers or Organic supports conflict, restore a fixed profile or change the conflicting option.
