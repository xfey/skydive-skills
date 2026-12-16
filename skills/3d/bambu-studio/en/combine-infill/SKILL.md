---
name: bambu-studio-combine-infill
title: "Infill combination and wall contact"
description: "Print thicker sparse layers while preserving fine perimeter steps."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Strength", "Infill combination", "Preview", "Flow", "Infill/Wall overlap"]
sources:
  - title: "Bambu Lab Wiki · Strength Advanced Setting - Bambu Studio"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/strength-advance-settings"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Infill combination and wall contact

**Prepare → Process → Strength → Advanced → Infill combination** groups eligible sparse layers. The walls retain the original layer height.

- Studio chooses a whole multiple within its nozzle limit. For example, two 0.20 mm wall layers can share a 0.40 mm infill pass with a 0.4 mm nozzle.

- Step through adjacent layers in **Preview**. An empty interior on one layer can be intentional if a thicker sparse path appears on the next.

![Separate layers / Combined infill](./assets/controls.svg)

- Compare **Flow** and estimated time. A thick pass needs more volume per millimetre, so the material’s flow limit can reduce speed gains.

- Adjust **Infill/Wall overlap** separately. More overlap can close perimeter gaps, while too much can leave visible ridges outside.
