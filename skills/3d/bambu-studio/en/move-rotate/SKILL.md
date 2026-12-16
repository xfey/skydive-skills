---
name: bambu-studio-move-rotate
title: "Move and rotate in local or world axes"
description: "Position a part relative to its parent and distinguish translation from rotation."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Move", "Position", "World coordinates", "Object coordinates", "Objects", "Rotate"]
sources:
  - title: "Bambu Lab Wiki · Move Function in Bambu Studio"
    url: "https://wiki.bambulab.com/en/bambu-studio/skills/move"
  - title: "BambuStudio · GizmoObjectManipulation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GizmoObjectManipulation.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Move and rotate in local or world axes

**Prepare → Move** (**M** on all three platforms). Drag an axis arrow to constrain motion or type a **Position** value in mm and press Return.

- **World coordinates** use the plate axes. **Object coordinates** follow the rotated object, so local X may run diagonally across the bed.

- A whole object settles against the bed. To offset a component vertically, expand **Objects** and select the child part before changing Z.

![World axes / Rotated local axes](./assets/controls.svg)

- Press **R** for **Rotate** and drag a colored ring. A relative entry adds degrees to the current pose, while an absolute entry specifies the target angle.

- Rotate around Z for heading. Tilting about X or Y can change the lowest point, so set final XY placement after the tilt.
