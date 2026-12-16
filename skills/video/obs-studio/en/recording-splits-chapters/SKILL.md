---
name: obs-studio-recording-splits-chapters
title: "Recording splits, names and chapter markers"
description: "Rotate files by elapsed time, size or hotkey and mark navigation points inside a hybrid recording."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Automatic File Splitting", "Filename Formatting", "Split Recording File"]
sources:
  - title: "Hybrid MP4 & Hybrid MOV Formats"
    url: "https://obsproject.com/kb/hybrid-mp4"
  - title: "Standard Recording Output Guide"
    url: "https://obsproject.com/kb/standard-recording-output-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/en-US.ini"
---

# Recording splits, names and chapter markers

A split starts a new file while the recording session continues. A chapter adds a navigation point inside the current file.

1. In `Settings > Output` choose `Advanced` for `Output Mode`. Open `Recording` and set `Type` to `Standard`. Set `Recording Path` for all segments.

2. Enable `Automatic File Splitting`. Choose `Split by Time` and enter `Split Time` or select `Split by Size` and enter `Split Size`. File boundaries can follow the next suitable keyframe.

3. Use `Only split manually` and bind `Split Recording File` in `Settings > Hotkeys` for operator-triggered boundaries. Splitting preserves the active recording session.

![Equal time, equal size and manual boundaries divide a recording differently](./assets/diagram.svg)

4. Open `Settings > Advanced > Recording` and include date and time in `Filename Formatting`. For example `%CCYY-%MM-%DD_%hh-%mm-%ss` distinguishes starts down to seconds.

5. For one navigable file choose Hybrid MP4. Bind `Add Chapter Marker (Hybrid MP4 only)` in OBS 31 or `Add Chapter Marker (Hybrid MP4/MOV only)` in newer versions. Chapter visibility depends on the player or editor.
