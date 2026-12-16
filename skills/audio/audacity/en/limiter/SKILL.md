---
name: audacity-limiter
title: "Limiter threshold and make-up target"
description: "Separate the onset of limiting from the output ceiling and tune peak smoothing."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Limiter", "Make-up target (dB)", "Legacy Limiter"]
sources:
  - title: "Audacity Manual · Limiter"
    url: "https://manual.audacityteam.org/man/limiter.html"
  - title: "Audacity Manual · Legacy Limiter"
    url: "https://manual.audacityteam.org/man/legacy_limiter.html"
  - title: "Audacity Manual · Compressor"
    url: "https://manual.audacityteam.org/man/compressor.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Limiter threshold and make-up target

The 3.6+ limiter maps the threshold to a make-up target. Lowering threshold while holding the target raises quieter material.

1. Open `Effect > Volume and Compression > Limiter`. Set `Make-up target (dB)` for the maximum sample level, for example −1 dB.

2. With `Threshold (dB)` at −5 and a −1 target, the difference provides 4 dB of gain below the knee. Match the two values for peak control without that lift.

3. Zero `Knee width (dB)` gives a sharp bend. A wider knee starts reducing gain gradually around the threshold.

![Input −5 dB threshold · Hard knee −1 dB target · Soft knee Gradual reduction](./assets/diagram.svg)

4. Increase `Lookahead (ms)` to start reducing gain ahead of a spike. A longer `Release (ms)` slows recovery and can suppress the next transient.

5. With zero knee and smoothing the result approaches clipping. For older hard/soft modes open `Effect > Legacy > Legacy Limiter`. Check true peaks separately for encoded delivery.
