---
name: audacity-auto-duck
title: "Auto Duck track order and fade timing"
description: "Use an unselected lower track to attenuate selected tracks above it and bridge short pauses."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Auto Duck", "Duck amount", "Maximum pause"]
sources:
  - title: "Audacity Manual · Auto Duck"
    url: "https://manual.audacityteam.org/man/auto_duck.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Auto Duck track order and fade timing

The first unselected track directly below the selected block controls ducking. Its own audio stays unchanged.

1. Stack the tracks to attenuate together. Place the synchronized control track **directly below** them. Select only the upper tracks across the required time range.

2. Choose `Effect > Volume and Compression > Auto Duck`. Set `Threshold` between control-track pauses and active sound (default −30 dB RMS). Above threshold the upper tracks dip.

3. `Duck amount` is the change applied to the upper tracks. The default −12 dB leaves about a quarter of the original amplitude.

![Upper · selected Target · Lower · unselected Control above threshold · Upper · result −12 dB during trigger](./assets/diagram.svg)

4. Increase `Maximum pause` to keep gain down across brief breaks. Recovery also needs a gap at least as long as the down and up fades combined.

5. Outer fades start before or finish after the trigger interval. Inner fades use time inside it. Drag the graph handles to balance lead-in and recovery.
