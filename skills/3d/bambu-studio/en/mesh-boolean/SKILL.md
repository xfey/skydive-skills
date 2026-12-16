---
name: bambu-studio-mesh-boolean
title: "Mesh Boolean operands and results"
description: "Control operand order for difference and distinguish union from intersection."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Mesh Boolean", "Union", "Merge", "Difference", "Intersection", "Keep original models"]
sources:
  - title: "Bambu Lab Wiki · Mesh boolean"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/mesh-boolean"
  - title: "BambuStudio · GLGizmoMeshBoolean.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMeshBoolean.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Mesh Boolean operands and results

**Prepare → Mesh Boolean** (**B** on all platforms). Select two or more objects, or one parent containing multiple meshes for part operations.

- **Union** combines occupied volumes and eliminates internal overlaps. Use **Merge** instead when the separate components need later repositioning.

- For **Difference**, put the body in A and the cutter in B. Swapping the sets changes which side survives. Extend a through-cutter beyond both faces.

![Difference · A − B / Intersection · A ∩ B](./assets/controls.svg)

- **Intersection** keeps only shared volume. Faces meeting at an edge or just touching enclose no common solid.

- Use **Keep original models** if available to compare operands. For a failed operation, fix open edges or self-intersections and retry with real overlap.
