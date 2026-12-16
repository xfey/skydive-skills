---
name: bambu-studio-seam-placement
title: "Seam position and painted constraints"
description: "Steer layer starts with automatic placement, enforced regions and blockers."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Seam", "Seam position", "Aligned", "Nearest", "Back"]
sources:
  - title: "Bambu Lab Wiki · Seam settings"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/Seam"
  - title: "BambuStudio · GLGizmoSeam.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoSeam.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Seam position and painted constraints

**Prepare → Process → Quality → Seam → Seam position** controls where closed perimeters start and finish. **Aligned** favors candidates near the previous seam.

- **Nearest** favors a short move among suitable corners. **Back** biases seams toward the rear of the plate, so rotating the object changes the affected face.

- **Random** distributes starts over different layers. It breaks a long vertical line into scattered marks that can remain visible on smooth walls.

![Aligned / Random](./assets/controls.svg)

- Select the object → **Seam painting** (**P** on all platforms). Left paints **Enforce seam**, right paints **Block seam**, and **Shift + left** erases the mask.

- Use **Circle** for visible facets or **Sphere** for all facets in reach. Paint a narrow vertical strip across the intended layers. Reslice and enable **Preview → Seams** to see which start points were chosen.
