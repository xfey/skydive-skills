---
name: audacity-export-multiple
title: "Export Multiple by labels or tracks"
description: "Map point or region labels to files, export individual tracks and choose a numbering rule."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Multiple Files", "Labels", "Tracks", "Export Audio"]
sources:
  - title: "Audacity Manual · Exporting multiple audio files"
    url: "https://manual.audacityteam.org/man/export_multiple.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Export Multiple by labels or tracks

Point labels mark starts, region labels define explicit spans and track splitting uses the project’s vertical layout.

1. Use `File > Export Audio` **⌘⇧E** (**Ctrl+Shift+E**). Select `Multiple Files` under `Export Range` and set the destination and format.

2. Under `Split files based on`, choose `Labels`. Place the uppermost label track below the audio to mix. Only that label track supplies boundaries.

3. Each point runs to the next point or audio end. Enable `Include audio before first label` for the opening segment. Region labels export only their own spans.

![Label starts A · 0 s / B · 5 s · First file 01-A.wav · 0–5 s · Second file 02-B.wav · 5–9 s](./assets/diagram.svg)

4. Choose `Tracks` instead for one file per audible audio track. `Trim blank space before first clip` removes leading offsets, so leave it off for aligned stems.

5. `Using Label/Track Name` keeps names. `Numbering before Label/Track Name` produces 01-A, 02-B. `Numbering after File name prefix` replaces names with a shared prefix and sequence.
