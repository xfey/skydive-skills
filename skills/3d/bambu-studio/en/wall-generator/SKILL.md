---
name: bambu-studio-wall-generator
title: "Classic and Arachne thin walls"
description: "Compare fixed extrusion widths and variable-width paths at tapered edges."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Wall generator", "Classic", "Strength", "Detect thin wall", "Arachne"]
sources:
  - title: "Bambu Lab Wiki · Introduction to wall generator"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/wall-generator"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Classic and Arachne thin walls

**Prepare → Process → Quality → Wall generator**. Enable **Advanced** for transition controls. Compare both generators at the same nozzle and wall count.

- **Classic** uses nominal line widths. Where another wall cannot fit it can leave a gap, add gap infill or drop a very narrow region.

- With Classic, try **Strength → Detect thin wall** for eligible single-line features. Inspect the result along the full length of a taper.

![Classic · fixed width / Arachne · taper](./assets/controls.svg)

- **Arachne** varies width and line count. **Minimum feature size** filters fine details, while **Minimum wall width** limits how narrow a generated bead can become.

- Increase **Wall transition length** to spread changes over a longer distance. Compare actual contours and gap infill under **Preview → Line Type**.
