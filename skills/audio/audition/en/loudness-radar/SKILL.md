---
name: audition-loudness-radar
title: "Loudness Radar history and meter scales"
description: "Read the radar sweep, momentary ring and true peak display at the end of a mix."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Loudness Radar Meter", "Loudness Meter", "True Peak"]
sources:
  - title: "How to use special effects with Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/special-effects.html"
  - title: "Adjusting loudness to match across the file | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# Loudness Radar history and meter scales

The radar records loudness history during playback. Matching files requires a separate gain operation.

1. On the **Mix** track place `Special > Loudness Radar Meter` in the last Effects Rack slot in use. Use post-fader processing to include Mix fader moves in the reading.

2. Set **Target Loudness** in LUFS or LKFS. A relative reading of +2 LU is two loudness units above that target.

![Radar Speed · Time per rotation · Loudness History · Level over time · True Peak · Separate peak reading](./assets/diagram.svg)

3. **Radar Speed** sets time per sweep. **Radar Resolution** sets the loudness interval between circles. Increase sweep duration to see longer trends.

4. Follow the outer **Momentary** ring for short changes. **EBU +9** gives a narrower range than **EBU +18**. Read **True-peak Level** separately from program loudness.

5. Reset the meter before a complete pass. Use **Loudness Meter** for a linear history view or `Window > Match Loudness` to process rendered files.
