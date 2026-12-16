---
name: davinci-resolve-relink-source-folders
title: "Relink Selected Clips, Change Source Folder and Conform Lock"
description: "Remap an unchanged folder tree, search for moved sources or correct a single mismatched timeline event."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Relink", "offline media", "Change Source Folder", "Conform Lock"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 405–408, 1158"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=405"
---

# Relink Selected Clips, Change Source Folder and Conform Lock

Relinking changes the media behind a pool item across its uses. Conform Lock targets one timeline event and its association with a pool item.

1. On Media (**Shift+2**), use Media Pool list view to compare File Path, File Name, Start TC and duration. Group selections by original volume or camera before searching repeated filenames.

2. If only the root changed, right-click selected clips → `Change Source Folder`. Replace the old path prefix with its new location, retaining the relative folders.

3. If files were reorganized, choose `Relink Selected Clips` and point to their closest shared folder. A deep search scans subdirectories for missing matches.

![Root remapping, file search and timeline event reassignment](./assets/diagram.svg)

4. Relink uses filename and timecode. Two cards may share both. Restrict the search folder and compare the first used frame with the reference edit.

5. For a single wrong match on Edit select the intended source in the Media Pool, then right-click the timeline event → `Conform Lock with Media Pool Clip`. The source must cover the event. If timecode differs, its first frame aligns with the start of the event.
