---
name: bambu-studio-mesh-repair
title: "Non-manifold repair and mesh simplification"
description: "Resolve open boundaries and reduce triangle count without losing critical edges."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Objects", "Fix model", "Simplify Model", "Detail level", "Decimate ratio", "Show wireframe"]
sources:
  - title: "Bambu Lab Wiki · Fix Model"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/fix-model"
  - title: "Bambu Lab Wiki · Simplify Model"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/simplify-model"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Non-manifold repair and mesh simplification

**Prepare → Objects** flags problematic meshes. Click the warning or right-click → **Fix model** where available. Open edges can leave ambiguous interiors.

- The Microsoft repair route requires Windows 10/11. If absent on macOS or Linux, close holes and resolve intersecting shells in the source mesh editor, then reimport.

- For excess triangles, right-click → **Simplify Model**. Compare **Detail level** with **Decimate ratio**. A larger reduction removes more facets.

![Open boundary / Closed mesh](./assets/controls.svg)

- Use **Show wireframe** on curved rims and small openings. Check remapped colors and seam masks if using **Keep all painting**.

- Choose **Apply**, reslice and inspect sections through the repair. A closed mesh can still contain a filled-in hole that was meant to stay open.
