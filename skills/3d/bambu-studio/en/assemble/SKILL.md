---
name: bambu-studio-assemble
title: "Assemble by points or faces"
description: "Constrain relative distance, face alignment and center coincidence between parts."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Assemble", "Merge", "Point and point assembly", "Shift", "Face and face assembly", "Parallel"]
sources:
  - title: "Bambu Lab Wiki · Assemble Tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/assemble"
  - title: "BambuStudio · GLGizmoAssembly.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAssembly.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Assemble by points or faces

Select two components in **Prepare → Assemble** (**Y** on macOS, Windows and Linux). For free Z placement, select the objects and right-click → **Merge** before opening the tool.

- Choose **Point and point assembly**. Hold **Shift** and pick one point on each component, then enter the required distance.

- For **Face and face assembly**, pick a planar face on each part. A narrow bevel can give a different normal from the broad adjacent face.

![Point spacing / Parallel faces](./assets/controls.svg)

- Use **Parallel** to align planes and set their separation. **Center coincidence** brings their centers together.

- **Flip by Face 2** changes the second component’s orientation. Check the opposite side for unintended overlap before moving the parent.
