---
name: audacity-contrast
title: "Foreground and background RMS contrast"
description: "Compare representative selections with the 20 dB background-audio criterion in WCAG 1.4.7."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Contrast", "RMS", "WCAG 1.4.7"]
sources:
  - title: "Audacity Manual · Contrast"
    url: "https://manual.audacityteam.org/man/contrast.html"
  - title: "Audacity Manual · Analyze Menu"
    url: "https://manual.audacityteam.org/man/analyze_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Foreground and background RMS contrast

Contrast compares average RMS levels. A short high peak alone says little about sustained background level.

1. Select representative foreground speech and open `Analyze > Contrast`. Avoid adding a long silent lead-in to the measured interval.

2. Click `Measure selection` on the `Foreground` row. The time fields report the measured span. Change the selection on the track itself.

3. Select background alone at its actual mix level. Use `Measure selection` on the `Background` row. A louder background gives a negative difference.

![Foreground −18 dB RMS · Background −41 dB RMS · Contrast Result 23 dB ≥ 20 dB](./assets/diagram.svg)

4. Read `Contrast Result`. Subtract background from foreground. −18 dB minus −41 dB gives 23 dB, above the tool’s 20 dB pass threshold.

5. After a level change, remeasure the affected row. `Export` writes the results. The comparison covers the selected intervals only.
