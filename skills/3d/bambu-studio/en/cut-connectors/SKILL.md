---
name: bambu-studio-cut-connectors
title: "Plug, dowel and snap connectors"
description: "Lay out connector holes and tune lateral clearance separately from seating depth."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cut", "Planar", "Add connectors", "Cut to parts", "Plug", "Dowel"]
sources:
  - title: "Bambu Lab Wiki · Cut Tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/cut-tool"
  - title: "BambuStudio · GLGizmoAdvancedCut.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAdvancedCut.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Plug, dowel and snap connectors

**Prepare → Cut** (**C**) → **Planar → Add connectors**. Position the plane first. Connectors require separate outputs, so leave **Cut to parts** off.

- Choose **Plug** for a projection on one half and a matching recess. **Dowel** produces opposing holes and a separate pin. **Snap** adds a retaining profile.

- Click inside the cut contour. Drag markers away from thin edges until the full depth fits both halves. Space two connectors apart to resist rotation.

![Plug · integral / Dowel · separate](./assets/controls.svg)

- Adjust **Size** and **Depth ratio** with their **Tolerance** fields. Increase lateral allowance for binding sides or depth allowance for bottoming out. Choose **Confirm connectors**.

- Choose **Perform cut**. For a dowel, locate the separate pin before arranging. Inspect the holes in successive slices to catch a recess breaking through a sidewall.
