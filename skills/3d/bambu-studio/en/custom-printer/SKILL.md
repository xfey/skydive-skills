---
name: bambu-studio-custom-printer
title: "Custom printer and nozzle profiles"
description: "Define the printable envelope and generate matching material and process choices."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Printer", "Create printer", "Create Printer", "Create Nozzle for Existing Printer", "Nozzle Diameter", "Printable Space"]
sources:
  - title: "Bambu Lab Wiki · Create a Custom Printer or Nozzle"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/3rd-party-printer-profile"
  - title: "BambuStudio · PresetComboBoxes.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/PresetComboBoxes.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Custom printer and nozzle profiles

**Prepare → Printer → Create printer** opens the custom profile wizard. For a listed model, **Select/Remove printers(system presets)** enables its maintained profiles.

- Choose **Create Printer** for a new machine or **Create Nozzle for Existing Printer** for another diameter on an existing custom machine.

- Select vendor, model and **Nozzle Diameter**. Enter **Printable Space**, **Origin** and **Max Print Height** in mm. A bed texture only changes the visual reference.

![Bed · XY origin / Height · Z limit](./assets/controls.svg)

- Choose a compatible **Printer Preset** to inherit machine settings. Use **Create Based on Current Printer** or templates to supply filament and process presets.

- Select the resulting printer in Prepare. Review dimensions, motion limits and machine G-code before exporting, since copied settings follow the source printer.
