---
name: bambu-studio-skirt-raft
title: "Skirt loops and raft separation"
description: "Distinguish a detached priming outline from a foundation under the model."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Skirt loops", "Skirt distance", "Skirt height", "Support", "Raft"]
sources:
  - title: "Bambu Lab Wiki · Support"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Skirt loops and raft separation

**Prepare → Process → Others → Skirt loops** adds perimeter passes around the first layer. Zero disables them. Use the detached lines to see extrusion before the part starts.

- **Skirt distance** offsets the outline from the object or brim. **Skirt height** repeats it for more layers. A separated skirt does little to anchor corners.

- For a foundation open **Process → Support → Raft → Raft layers**. A positive count raises the model onto printed layers across its footprint.

![Skirt · plan / Raft · section](./assets/controls.svg)

- **Raft expansion** enlarges the footprint. **Raft contact Z distance** controls the separation above the raft. Too small a gap can fuse the bottom to it.

- Step through the lowest layers in **Preview** to locate the first model layer. Count the raft when planning height-based events or comparing time and material.
