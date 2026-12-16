---
name: bambu-studio-project-files
title: "3MF projects and geometry import"
description: "Choose what survives a transfer between projects and save a reusable plate layout."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: [".3mf", "Open as project", "Import geometry only", "Save Project", "⌘S", "Ctrl+S"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 3mf Compatibility"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/3mf-compatibility"
  - title: "BambuStudio · MainFrame.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/MainFrame.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 3MF projects and geometry import

Drag a Studio **.3mf** into **Prepare**. Choose **Open as project** to load the original workspace. Save pending changes before replacing the current project.

- **Import geometry only** brings shapes into the active project. Use it when the destination printer, filament list and process should stay in effect.

- A project can retain several plates, relative part positions, paint, modifiers and preset values. STL carries a triangle surface with no Studio process settings.

![Open as project / Import geometry only](./assets/controls.svg)

- **File → Save Project** with **⌘S** (**Ctrl+S** on Windows/Linux) updates the editable file. Use **Save Project as** to branch before changing printer or nozzle.

- A sliced .gcode.3mf packages a print job. Keep the project 3MF alongside it to change geometry or regenerate paths for another machine.
