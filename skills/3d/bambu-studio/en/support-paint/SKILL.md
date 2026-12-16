---
name: bambu-studio-support-paint
title: "Support painting and angle-limited fill"
description: "Paint enforcers and blockers on connected facets and isolate hidden faces."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Supports Painting", "Enforce supports", "Block supports", "Shift + left", "Circle", "Sphere"]
sources:
  - title: "Bambu Lab Wiki · Support Painting Guide"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support-painting"
  - title: "BambuStudio · GLGizmoFdmSupports.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoFdmSupports.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Support painting and angle-limited fill

**Prepare → select object → Supports Painting** (**L** on all platforms). Enable support and pick a manual type to rely on painted targets or auto to refine detection.

- Left-drag for **Enforce supports**, right-drag for **Block supports**. **Shift + left** erases either mark and restores the underlying rule.

- **Circle** paints visible facets. **Sphere** also reaches hidden facets inside its volume. Rotate behind a thin wall to check the reverse side.

![Enforced contact / Blocked contact](./assets/controls.svg)

- **Fill** expands over connected faces. Reduce **Smart fill angle** to stop at gentler creases. **Gap Fill** absorbs small missed islands into neighboring marks.

- Set **Highlight overhang areas**, then **On overhangs only** to restrict strokes. Reslice to inspect actual branches, which can pass beneath a blocked contact.
