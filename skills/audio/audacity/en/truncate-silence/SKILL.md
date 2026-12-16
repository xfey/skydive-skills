---
name: audacity-truncate-silence
title: "Truncate Silence and proportional pause compression"
description: "Shorten detected pauses to a fixed limit or preserve a fraction of the excess across synchronized tracks."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Truncate Silence", "Truncate Detected Silence", "Compress Excess Silence"]
sources:
  - title: "Audacity Manual · Truncate Silence"
    url: "https://manual.audacityteam.org/man/truncate_silence.html"
  - title: "Audacity Manual · Sync-Locked Track Groups"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Truncate Silence and proportional pause compression

This effect removes time. A gate changes level while keeping duration intact.

1. Select the tracks and open `Effect > Special > Truncate Silence`. Under `Detect Silence` set `Threshold` above the noise floor, below quiet wanted sounds.

2. `Duration` is the minimum continuous time below threshold. At 1 s, a 0.7 s break stays untouched.

3. Choose `Truncate Detected Silence` and set `Truncate to` to cap longer detected pauses. A 4 s pause with a 0.5 s cap becomes 0.5 s.

![Detected pause 4 s · Fixed limit 0.5 s · 50% of excess 1 + 1.5 = 2.5 s](./assets/diagram.svg)

4. `Compress Excess Silence` applies `Compress to` only to the excess. With 1 s detection and 50%, a 4 s gap becomes 1 + (4 − 1) × 0.5 = 2.5 s.

5. Leave `Truncate tracks independently` off to remove only common silence. Enabling it can change the timing between tracks.
