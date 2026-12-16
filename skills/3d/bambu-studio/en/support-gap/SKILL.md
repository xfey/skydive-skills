---
name: bambu-studio-support-gap
title: "Support gaps and dense interface layers"
description: "Tune separation vertically and laterally while supporting the first model lines."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Support", "Top Z distance", "Bottom Z distance", "Support/object xy distance", "Top interface layers", "Bottom interface layers"]
sources:
  - title: "Bambu Lab Wiki · Support"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Support gaps and dense interface layers

**Prepare → Process → Support → Advanced → Top Z distance** sets the vertical gap below the supported model. For same-material supports start with the profile’s nonzero value.

- A smaller gap limits sag but increases bonding. Larger gaps ease removal at the cost of rougher undersides. Inspect actual layers because heights can round to layer steps.

- **Bottom Z distance** separates support feet resting on the model. **Support/object xy distance** protects vertical sidewalls from lateral bonding.

![Top Z distance / Dense interface](./assets/controls.svg)

- **Top interface layers** builds a denser roof above the support body. Zero removes this roof. **Bottom interface layers** applies to the lower contact.

- Reduce **Top interface spacing** for closer lines. **Base pattern spacing** changes the sparser structure below. Compare **Support interface** and **Support** in Preview.
