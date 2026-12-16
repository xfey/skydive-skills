---
name: bambu-studio-skip-objects
title: "Skip a failed object during printing"
description: "Exclude selected footprints from the remaining job while continuing other objects."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Device", "Status", "active print", "Parts Skip", "Skip Objects", "Skip"]
sources:
  - title: "Bambu Lab Wiki · Remote Control & Monitoring"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/remote-control"
  - title: "BambuStudio · PartSkipDialog.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/PartSkipDialog.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Skip a failed object during printing

**Device → Status → active print → Parts Skip** opens **Skip Objects** on compatible printers. Bambu Handy also offers object skipping from supported active jobs.

- Match the plate diagram to the failed part using the bed edges and neighboring footprints. Zoom in before selecting closely packed copies.

- Select the affected object and verify the selected count. A multipart object can be one selectable unit, so an individual child may have no separate target.

![Select failed object / Remaining objects](./assets/controls.svg)

- Choose **Skip → Continue** to omit future paths for those objects. This cannot be undone. Selecting every object stops the job.

- If unavailable, check job support and object data. Studio disables skipping for a plate with over 64 objects. Pause instead when detached material threatens the remaining paths.
