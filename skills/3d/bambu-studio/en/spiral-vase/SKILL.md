---
name: bambu-studio-spiral-vase
title: "Spiral vase and continuous Z motion"
description: "Convert a single outline into a continuous wall while retaining a solid base."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Special mode", "Spiral vase", "Wall loops", "Top shell layers", "Sparse infill density"]
sources:
  - title: "Bambu Lab Wiki · Spiral Vase mode"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/spiral-vase"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Spiral vase and continuous Z motion

**Prepare → Process → Others → Special mode → Spiral vase**. Start with a solid envelope whose sections each have one continuous exterior outline.

- Accept the parameter adjustments. **Wall loops** becomes 1, **Top shell layers** becomes 0 and **Sparse infill density** becomes 0%.

- **Strength → Bottom shell layers** still sets the solid base. Above it the nozzle rises gradually through each circuit, avoiding a discrete seam at every turn.

![Stacked loops / Continuous rise](./assets/controls.svg)

- For more wall thickness adjust **Quality → Line width → Outer wall** within nozzle limits. An already hollow mesh can introduce a second contour.

- Follow the transition above the base in **Preview**. Separate islands, internal partitions or branches that need jumps break the single-path assumption.
