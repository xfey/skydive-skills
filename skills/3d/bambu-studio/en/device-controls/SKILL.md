---
name: bambu-studio-device-controls
title: "Device status, speed and temperature overrides"
description: "Read live temperatures and AMS status and apply a runtime speed level."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Device", "Select printer", "Status", "Control", "AMS", "Silent"]
sources:
  - title: "Bambu Lab Wiki · Remote Control & Monitoring"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/remote-control"
  - title: "BambuStudio · StatusPanel.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/StatusPanel.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Device status, speed and temperature overrides

**Device → Select printer → Status**. The active job shows progress and remaining time. Check the device name before using the **Control** panel.

- Inspect **AMS** slot colors, material type and active feed. A project color in Preview alone cannot show which spool is physically loaded.

- Open the speed control during printing. **Silent** reduces speed, **Standard** restores baseline, and **Sport** or **Ludicrous** request higher rates on supported printers.

![Target and measured / Speed · runtime change](./assets/controls.svg)

- These levels affect the running job. For persistent or feature-specific limits edit **Process → Speed** and reslice. Faster motion also raises required volumetric flow.

- Read measured and target nozzle and bed temperatures separately. Edit an available target and confirm the change. A later G-code command can replace a live override.
