---
name: bambu-studio-svg-shapes
title: "SVG relief, cutouts and surface projection"
description: "Scale vector outlines, place them on curved faces and switch volume roles."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Add part", "SVG", "Add SVG part", "Edit SVG", "Depth", "Use surface"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio Toolbar"
    url: "https://wiki.bambulab.com/en/bambu-studio/skills"
  - title: "BambuStudio · GLGizmoSVG.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoSVG.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# SVG relief, cutouts and surface projection

In **Prepare**, right-click a model → **Add part → SVG** or use **Add SVG part** where shown. Select a local SVG with filled closed outlines.

- Convert thin strokes or live lettering to outlined shapes in the source if the import loses them. Check enclosed holes after import.

- Select the child → **Edit SVG**. Lock aspect ratio before entering width or height. **Depth** acts along the emboss direction.

![Flat profile / Use surface](./assets/controls.svg)

- Enable **Use surface** to follow a curved target. Adjust the distance so the relief overlaps the parent everywhere, including the ends.

- **Operation → Join** creates positive material, **Cut** removes it, and **Modifier** restricts settings to the overlap. Slice through the narrowest opening to check detail.
