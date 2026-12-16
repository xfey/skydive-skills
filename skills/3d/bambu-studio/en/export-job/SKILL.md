---
name: bambu-studio-export-job
title: "Sliced 3MF, G-code, Send and Print plate"
description: "Choose an editable project, local machine instructions, queued transfer or immediate print."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Preview", "Print plate", "Bed Leveling", "Send", "Send all", "Export"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio Quick Start Guide"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/studio-quick-start"
  - title: "BambuStudio · MainFrame.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/MainFrame.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Sliced 3MF, G-code, Send and Print plate

**Preview → Print plate** opens the selected plate’s print dialog. Check destination printer, nozzle, material mapping and available options such as **Bed Leveling** before starting.

- Expand the action menu → **Send** to transfer a sliced job to supported printer storage for later selection. **Send all** transfers multiple sliced plates where available.

- **File → Export → Export plate sliced file** uses **⌘G** (**Ctrl+G** on Windows/Linux) and writes a sliced .gcode.3mf package suitable for compatible local playback.

![Send · store job / Print plate · start job](./assets/controls.svg)

- Choose **Export G-code** for raw machine instructions on targets that accept them. After changing machine, nozzle or bed configuration regenerate paths from the project.

- Keep **Save Project** separate for an editable .3mf. For offline use copy the supported sliced format to microSD or the printer’s removable storage and select the job there.
