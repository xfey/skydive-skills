---
name: bambu-studio-negative-parts
title: "Editable cavities with negative parts"
description: "Subtract a primitive or imported mesh only from its parent at slice time."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Add negative part", "Cylinder", "Load...", "Objects", "Slice plate", "Preview"]
sources:
  - title: "Bambu Lab Wiki · Negative Part"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/subtract-a-part"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Editable cavities with negative parts

**Prepare → right-click object → Add negative part → Cylinder**. Choose **Load...** for a custom closed cutting mesh.

- Expand **Objects** and select the negative child. **S** adjusts diameter and depth, **R** turns the axis, and **M** sets penetration.

- Project through both surfaces for a bore. End inside the solid for a blind recess. A cutter entirely inside makes a sealed cavity.

![Negative volume / Sliced opening](./assets/controls.svg)

- Subtraction is scoped to the parent. An adjacent independent object can still fill the same space. Move the cutter within the intended object tree.

- **Slice plate → Preview** and scrub from the floor to the opening. Look for wall loops around the void. Save as a project 3MF to retain the editable cutter.
