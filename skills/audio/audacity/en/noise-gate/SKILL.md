---
name: audacity-noise-gate
title: "Noise Gate threshold and timing"
description: "Set the closing level, attenuation, hold time and stereo linkage for gaps between sounds."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Noise Gate", "Analyze Noise Level", "Stereo Linking"]
sources:
  - title: "Audacity Manual · Noise Gate"
    url: "https://manual.audacityteam.org/man/noise_gate.html"
  - title: "Audacity Manual · Noise Reduction"
    url: "https://manual.audacityteam.org/man/noise_reduction.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Noise Gate threshold and timing

A gate attenuates quiet intervals. Noise audible underneath a loud signal passes through while the gate is open.

1. Select a passage beginning with at least half a second of noise alone. Open `Effect > Noise Removal and Repair > Noise Gate`.

2. Under `Select Function`, run `Analyze Noise Level`. Note the suggested threshold, select the full target and reopen in `Gate` mode.

3. Set `Gate threshold (dB)` between the noise floor and the quietest wanted material. A `Level reduction (dB)` of −12 keeps some room tone.

![Threshold Below → close · Hold and decay Delay the fall · Output Quieter gaps](./assets/diagram.svg)

4. `Attack (ms)` controls opening. Increase `Hold (ms)` to bridge short dips and `Decay (ms)` to close gradually after the hold.

5. Choose `Link Stereo Tracks` for equal gain changes on both sides. Independent gating can shift the stereo image when only one side crosses threshold.
