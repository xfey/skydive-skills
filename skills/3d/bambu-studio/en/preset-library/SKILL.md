---
name: bambu-studio-preset-library
title: "User presets and project settings"
description: "Keep printer, material and process copies distinct from settings embedded in a 3MF."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Printer", "Edit preset", "User Preset", "Save preset"]
sources:
  - title: "Bambu Lab Wiki · How to Create Custom Preset"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/preset"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# User presets and project settings

**Prepare → Printer** determines available processes and filaments. Choose the actual nozzle diameter first, then use **Edit preset** beside the relevant entry.

- For a material copy, edit a compatible filament’s temperature, flow or cooling. Click the disk icon and name the **User Preset**. The system original stays available.

- For a reusable process, switch **Process → Global**, change quality, strength or support, then use **Save preset** beside the process selector.

![System → user copy / Project · three profiles](./assets/controls.svg)

- A newly opened 3MF can supply project-specific settings absent from the local list. Save a named user copy to make those settings available in other projects.

- If a saved preset disappears after switching printers, check nozzle and compatibility filters. Save the project itself to retain local part overrides and layout.
