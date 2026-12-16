---
name: bambu-studio-prime-tower
title: "Prime tower width, ribs and material volume"
description: "Reserve tower space and separate nozzle priming from color flushing."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Prime tower", "Enable", "Rib wall", "Width", "Extra rib length"]
sources:
  - title: "Bambu Lab Wiki · Prime tower"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/prime-tower"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Prime tower width, ribs and material volume

**Prepare → Process → Others → Prime tower → Enable**. A tower can appear for material changes or smooth timelapse. It restores stable extrusion before returning to the part.

- Drag its footprint in Prepare to clear objects, brims and excluded bed zones. Reslice because the actual footprint depends on the job.

- Disable **Rib wall** to edit **Width** on a conventional tower. With ribs enabled, Studio maintains a square footprint and controls the width automatically.

![Adjustable width / Rib wall · fixed width](./assets/controls.svg)

- **Extra rib length** extends the stabilizing ribs. **Brim width** changes the base contact. Inspect nearby first-layer paths after either change.

- In Studio 2.x edit the filament preset’s **Filament → Basic information → Filament prime volume** where available. It sets material deposited on the tower per change. The directional flushing matrix controls color clearing separately.
