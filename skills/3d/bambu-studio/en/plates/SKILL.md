---
name: bambu-studio-plates
title: "Plate selection, locking and slicing"
description: "Move objects across plates and control which layout participates in global operations."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Add plate", "Lock current plate", "Slice plate", "Slice all", "Preview"]
sources:
  - title: "Bambu Lab Wiki · Plates Management"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/plates_management"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Plate selection, locking and slicing

**Prepare → Add plate** creates another build area. Click blank space on a plate to make it current and use its name control to identify the batch.

- Drag an object onto the destination plate. Check its full footprint against the printable outline and excluded corners.

- Use **Lock current plate** at the plate edge to preserve that layout during global arrangement and orientation. Unlock it to include the objects again.

![Active plate / Locked layout](./assets/controls.svg)

- **Slice plate** calculates the active plate. Expand its arrow for **Slice all** to process the project and compare the individual estimates in **Preview**.

- Switch plates in Preview to change the displayed paths and print target. Slicing several plates leaves each with its own first layer and job.
