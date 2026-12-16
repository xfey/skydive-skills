---
name: bambu-studio-color-schemes
title: "Speed, flow and thermal color schemes"
description: "Correlate material, extrusion dimensions and cooling at one location on a layer."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Preview", "Color Scheme", "Filament", "Speed", "Flow", "Line Width"]
sources:
  - title: "Bambu Lab Wiki · View slicing information"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Speed, flow and thermal color schemes

**Preview → Color Scheme** changes what the colors encode. Keep the layer and camera fixed. Read each new legend because equal colors can represent different quantities.

- **Filament** shows project material assignments. Check painted borders and support interfaces before assigning the actual AMS slots.

- **Speed** maps motion targets and **Flow** shows volume per second. Two lines at the same speed can have different flow if their **Line Width** or **Layer Height** differs.

![Speed · mm/s / Flow · mm³/s](./assets/controls.svg)

- Compare **Layer Time** with **Fan Speed** at narrow upper sections. A short layer can trigger higher fan speed or cooling slowdown.

- **Temperature** shows planned nozzle targets, including first-layer changes. For actual temperatures use the active printer’s **Device** readings.
