---
name: bambu-studio-tree-styles
title: "Tree styles and branch geometry"
description: "Choose Slim, Strong, Organic or Hybrid and adjust reach and stiffness."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Support", "Type", "tree(auto)", "tree(manual)", "Style", "Tree Slim"]
sources:
  - title: "Bambu Lab Wiki · Support"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Tree styles and branch geometry

**Prepare → Process → Support → Type → tree(auto)** or **tree(manual)**, then **Style**. Pick explicitly to compare the same model across profiles.

- **Tree Slim** favors lighter branches and easy removal. **Tree Strong** reinforces branches for taller, less stable structures at added material cost.

- **Tree Organic** curves and merges nearby branches aggressively. With variable layer height choose a compatible style such as **Tree Hybrid**.

![Organic · shared trunk / Hybrid · flat deck](./assets/controls.svg)

- **Tree Hybrid** uses normal grid regions beneath large flat spans and tree branches elsewhere. Check the grid edge along curved transitions.

- Under **Tree Support**, increase **Branch diameter** for stiffness or decrease **Branch distance** for closer contacts. Larger **Branch angle** permits more lateral reach.
