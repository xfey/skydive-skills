---
name: final-cut-pro-program-loudness
title: "Program loudness with MultiMeter and true peaks"
description: "Measure an entire mix and calculate a gain change against a delivery target."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["MultiMeter", "LUFS", "LU-I", "true peak"]
sources:
  - title: "Apple · Work with audio roles in compound clips"
    url: "https://support.apple.com/guide/final-cut-pro/work-with-audio-roles-in-compound-clips-ver2adbd7173/mac"
  - title: "Apple · Level and Loudness controls"
    url: "https://support.apple.com/guide/final-cut-pro-logic-effects/level-and-loudness-controls-lgex1d0722a3/mac"
  - title: "Apple · Limiter"
    url: "https://support.apple.com/guide/final-cut-pro-logic-effects/limiter-lgex931a007e/mac"
---

# Program loudness with MultiMeter and true peaks

LU-I measures integrated loudness. LU-S covers the last three seconds. A peak meter alone cannot measure either.

1. To measure a stereo master, place its uncompressed audio in an empty matching project. Apply `Limiter` then `MultiMeter` from Effects (**⌘5**) to the stereo mix.

2. Open MultiMeter with the Audio inspector’s Controls button. Set Level to True Peak. Reset the meter and play the program once from start to finish without looping.

![Example target of −23 LUFS · −26 LUFS / Gain +3 dB / Limiter / MultiMeter](./assets/diagram.svg)

3. Subtract measured LU-I from the target. For a specified −23 LUFS target and a −26 LUFS reading, start with **+3 dB** of gain before limiting.

4. Set Limiter Gain for the correction and its true-peak output ceiling to the delivery spec. Reset and replay. Heavy limiting changes integrated loudness, so use the new reading for any further trim.
