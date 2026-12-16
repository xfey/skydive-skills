---
name: audacity-label-sounds
title: "Label Sounds and legacy silence detection"
description: "Detect pauses, bracket sounds or mark gaps using threshold and duration limits."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Label Sounds", "Minimum silence duration", "Label type"]
sources:
  - title: "Audacity Manual · Label Sounds"
    url: "https://manual.audacityteam.org/man/label_sounds.html"
  - title: "Audacity Manual · Silence Finder"
    url: "https://manual.audacityteam.org/man/silence_finder.html"
  - title: "Audacity Manual · Sound Finder"
    url: "https://manual.audacityteam.org/man/sound_finder.html"
  - title: "Audacity Manual · Analyze Menu"
    url: "https://manual.audacityteam.org/man/analyze_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Label Sounds and legacy silence detection

`Label Sounds` supersedes the older Silence Finder and Sound Finder analyzers. It places labels without shortening the audio.

1. Select the audio tracks and choose `Analyze > Label Sounds`. Exclude existing label tracks from the selection for a separate result track.

2. Set `Threshold level (dB)` above the background. Raising it toward zero treats more quiet material as silence. `Threshold measurement` selects peak, average or RMS detection.

3. Increase `Minimum silence duration` to avoid splitting at brief dips. `Minimum label interval` groups closely spaced sounds. Use ## in label text for a two-digit counter.

![Point before sound Onsets · Region around sounds Keep sounds · Region between sounds Mark gaps](./assets/diagram.svg)

4. For Silence Finder style splits, set `Label type` to `Point before sound`. `Maximum leading silence` controls how far before the onset a point can land.

5. Use `Region around sounds` for Sound Finder style spans, with leading and trailing margins. `Region between sounds` marks the intervening gaps instead.
