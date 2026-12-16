---
name: audacity-delay
title: "Delay spacing, level and pitch per repeat"
description: "Space echoes evenly or progressively and calculate their level, pitch and total tail length."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Delay", "Delay type", "Number of echoes"]
sources:
  - title: "Audacity Manual · Delay"
    url: "https://manual.audacityteam.org/man/delay.html"
  - title: "Audacity Manual · Reverb"
    url: "https://manual.audacityteam.org/man/reverb.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Delay spacing, level and pitch per repeat

Delay creates discrete repeats. Each step can change both the spacing and the sound of the next echo.

1. Select audio and open `Effect > Delay and Reverb > Delay`. Under `Delay type`, `Regular` gives fixed intervals. The bouncing modes shorten or lengthen successive intervals.

2. For one quarter note use `Delay time (seconds)` = 60 ÷ BPM. At 120 BPM, 0.5 s gives quarters and 0.25 s gives eighths.

3. Set `Delay level per echo (dB)` to −6 dB and `Number of echoes` to 3 for repeats at −6, −12 and −18 dB relative to the source.

![Regular 0.5 s per echo · Shorter gaps Accelerating · Longer gaps Slowing](./assets/diagram.svg)

4. `Pitch change per echo (semitones)` accumulates per repeat. For a rising figure without a speed change, choose a pitch-shifting algorithm under `Pitch change effect`.

5. Enable `Allow duration to change` to retain the tail. With regular spacing and no pitch change, three 0.5 s steps add 1.5 s. Fixed duration cuts off late echoes.
