---
name: fl-studio-split-mixer
title: "Split Mixer Tracks and trim PDC silence"
description: "Export aligned insert WAVs while accounting for buses, Master processing and latency padding."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Split mixer tracks", "Stems", "Trim PDC silence"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Split Mixer Tracks and trim PDC silence

1. From the main window choose `File > Export > Wave file` (**⌘R**, **Ctrl+R**). Set Full song, a common time range and WAV, then enable Split mixer tracks.

2. Each active Mixer track gets a separate file. Unmute intended tracks and name multi-output instrument destinations in the Mixer (**F9**). For files by Playlist row use `Playlist > Tools > Export all playlist tracks`.

3. Enable insert effects prints insert processing. Individual split tracks bypass Master effects. For a processed stereo reference export a separate unsplit pass with Enable master effects on.

![Insert A / B → Separate WAVs · Bus → Already summed · Trim PDC → Common origin](./assets/diagram.svg)

4. Enable Trim PDC silence to remove compensation padding from WAV starts. Turning it off retains the delay as silence. This switch changes file starts while APDC stays active.

5. Choose Cut remainder for matching lengths. When rebuilding, use either a printed bus or its constituent dry feeds. Summing both duplicates that material.
