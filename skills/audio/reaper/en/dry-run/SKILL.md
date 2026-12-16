---
name: reaper-dry-run
title: "Dry run render and loudness statistics"
description: "Inspect integrated loudness, short peaks and dynamic range without writing audio."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Dry run", "LUFS-I", "True peak", "LRA"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 418"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=418"
  - title: "REAPER Videos · Dry Render Run"
    url: "https://www.reaper.fm/videos.php#A1xYDfY_vdQ"
---

# Dry run render and loudness statistics

1. Use `File > Render…` **⌥⌘R** (**Ctrl+Alt+R**). Set the actual source, bounds, channels and tail. Disable normalization and limiting to measure the untreated mix.

2. Click `Dry run (no output)`. The render window processes the signal and collects statistics without creating the target audio files.

3. Select a file or track beneath the graph for multi-output jobs. Hover over the graph to correlate momentary peaks and loudness with timeline positions.

![Measurement windows](./assets/diagram.svg)

4. Read `LUFS-I` for gated integrated loudness and `LRA` for loudness range. `LUFS-M` uses 400 ms and `LUFS-S` uses three seconds, so their maxima can differ substantially.

5. Select true-peak statistics to include estimated intersample peaks. A sample peak below 0 dBFS can still yield a true peak above 0 dBTP.

6. Use `Export HTML stats` to keep the results. To repeat the current setup run `File: Dry run render project, using the most recent render settings` from **?** > `Main`.
