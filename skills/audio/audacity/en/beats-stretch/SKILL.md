---
name: audacity-beats-stretch
title: "Beats, measures and editable clip stretching"
description: "Align clip length to the musical grid and change pitch independently of speed."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Beats and Measures", "Pitch and Speed", "Time Signature Toolbar", "Pitch Shift"]
sources:
  - title: "Audacity Manual · Timeline"
    url: "https://manual.audacityteam.org/man/timeline.html"
  - title: "Audacity Manual · Time Signature Toolbar"
    url: "https://manual.audacityteam.org/man/time_signature_toolbar.html"
  - title: "Audacity Manual · Audio Clips"
    url: "https://manual.audacityteam.org/man/audacity_tracks_and_clips.html"
  - title: "Audacity Manual · Snapping Toolbar"
    url: "https://manual.audacityteam.org/man/snapping_toolbar.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Beats, measures and editable clip stretching

At 120 BPM in 4/4, each beat lasts 0.5 s and a bar lasts 2 s. Stretch handles let the clip fit that grid.

1. Right-click the timeline for `Beats and Measures`. Enable `View > Toolbars > Time Signature Toolbar` and set `Tempo` and `Time Signature`.

2. Enable `Snap` and choose a musical division. Hold **⌥** (**Alt**) while dragging an upper clip corner. A plain drag trims.

3. Drag outward to slow playback at constant pitch. Speed = original duration ÷ new duration × 100%. Stretching 3 s to 4 s gives 75%.

![4/4 · 120 BPM 6 beats · 3 s · Stretch to two bars 8 beats · 4 s · Pitch only 100 cents = 1 semitone](./assets/diagram.svg)

4. Use `Edit > Audio Clips > Pitch and Speed`. Enter semitones and cents or use **⌥↑/↓** (**Alt+↑/↓**) on a fully selected clip for semitone steps.

5. Pitch can change during playback. Stop to adjust speed. Applying a destructive effect renders the stretch and may split the processed portion.
