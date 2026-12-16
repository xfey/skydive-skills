---
name: obs-studio-stats-lag-diagnosis
title: "Stats and frame loss diagnosis"
description: "Distinguish rendering misses, encoding skips and network drops using separate counters and frame budgets."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Stats", "Frames missed due to rendering lag", "Skipped frames due to encoding lag", "Dropped Frames (Network)"]
sources:
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "Stream Connection Troubleshooting"
    url: "https://obsproject.com/kb/stream-connection-troubleshooting"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Stats and frame loss diagnosis

A frame must be composed, encoded and delivered. A counter rising at one stage points to a different constraint from a counter rising downstream.

1. Open `Docks > Stats` for the dock or `View > Stats` for the window. Click `Reset Stats` where available and compare counts over the same interval. **1000 / fps** gives 16.7 ms per frame at 60 fps and 33.3 ms at 30.

2. Rising `Frames missed due to rendering lag` means composition missed deadlines. Compare `Average time to render frame` with the budget. Cap game FPS, simplify stacked effects or reduce canvas workload. Averages can hide spikes.

3. If `Skipped frames due to encoding lag` rises while rendering is steady, try a faster preset, fewer simultaneous encodes, hardware encoding or a smaller output frame.

![Rendering, encoding and transmission losses occur at distinct pipeline stages](./assets/diagram.svg)

4. `Dropped Frames (Network)` counts stream delivery loss. Compare `Bitrate` with sustainable upload, try a different ingest server or lower the streaming bitrate. Local recordings bypass this network stage.

5. If several counters climb, isolate rendering first, then compare recording alone with concurrent streaming. Change one setting per measurement to identify the limiting stage.
