---
name: reaper-performance-meter
title: "Performance Meter, buffering and anticipative FX"
description: "Compare real-time block deadlines with track CPU cost and plug-in delay compensation."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Performance Meter", "RT CPU", "PDC", "Buffering"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 45"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=45"
  - title: "REAPER Videos · Adjusting the Buffer or Block Size"
    url: "https://www.reaper.fm/videos.php#303eDz-8SW0"
---

# Performance Meter, buffering and anticipative FX

1. Open `View > Performance Meter` **⌥⌘P** (**Ctrl+Alt+P**). Right-click and enable `Display realtime (RT) CPU` and `Display RT longest-block processing time`.

2. A block of 128 samples at 48 kHz lasts 128 ÷ 48000 × 1000 ≈ 2.67 ms. A long real-time block can miss this deadline even with low average CPU.

3. Display per-track FX usage and sort by CPU. Bypass a suspect chain while playing the same range. `PDC` reports compensation in samples and measures latency separately.

![One block at 48 kHz](./assets/diagram.svg)

4. Set block size under `Preferences > Audio > Device` or in the driver’s panel. Larger blocks allow more processing time and increase live monitoring latency.

5. In `Preferences > Audio > Buffering` enable `Anticipative FX processing`. `Render-ahead` lets eligible playback tracks work ahead in milliseconds. Live inputs still need real-time processing.

6. Right-click a track panel and choose `Track performance options > Prevent anticipative FX` to isolate a timing-sensitive chain. Compare RT usage before applying that exception elsewhere.
