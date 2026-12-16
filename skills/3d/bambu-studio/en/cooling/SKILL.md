---
name: bambu-studio-cooling
title: "Cooling thresholds, overhangs and auxiliary air"
description: "Map layer duration to fan speed and separate bridge cooling from auxiliary airflow."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Filament", "Filament settings", "Cooling", "Part cooling fan", "Initial layer fan", "Full fan speed at layer"]
sources:
  - title: "Bambu Lab Wiki · Cooling Settings"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/auto-cooling"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Cooling thresholds, overhangs and auxiliary air

**Prepare → Filament → edit icon → Filament settings → Cooling → Part cooling fan**. Set **Initial layer fan** and **Full fan speed at layer** for the initial cooling ramp.

- **Min fan speed threshold** pairs low speed with a longer layer time. **Max fan speed threshold** pairs high speed with a shorter time. Intermediate times interpolate.

- Enable **Slow printing down for better layer cooling** to give small layers more time. **Min print speed** sets the lower bound on this slowdown.

![Short layer · high fan / Long layer · low fan](./assets/controls.svg)

- **Force cooling for overhang and bridge** uses **Cooling overhang threshold** and **Fan speed for overhang** to supplement ordinary layer cooling.

- Adjust **Auxiliary part cooling fan** separately on equipped machines. Compare **Preview → Fan Speed** with **Layer Time** for part-fan changes on short layers.
