---
name: bambu-studio-ams-mapping
title: "AMS synchronization and print mapping"
description: "Bring physical spool data into a project and map sliced material IDs to loaded slots."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Device", "Select printer", "AMS", "Synchronize filament list from AMS", "Sync AMS and nozzle information", "Slice plate"]
sources:
  - title: "Bambu Lab Wiki · Use AMS on Bambu Studio"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/use-ams-on-bambu-studio"
  - title: "BambuStudio · Plater.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Plater.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# AMS synchronization and print mapping

**Device → Select printer → AMS**. Read each slot’s material and color. Use the edit icon for a manually identified spool before synchronizing.

- In **Prepare** click **Synchronize filament list from AMS** or **Sync AMS and nozzle information**. Inspect proposed replacements before applying them to a painted project.

- A project number identifies a preset and paint assignment. It can differ from the physical slot number. Changing a preset may require reslicing.

![Filament 1 → slot 3 / Filament 2 → slot 1](./assets/controls.svg)

- **Slice plate → Print plate** opens mapping for the destination printer. Read the project material above each match and the proposed AMS slot below.

- Click a match to choose a compatible slot manually. Recheck support interface and look-alike colors. If the actual polymer changes, update its project profile and slice again.
