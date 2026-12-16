---
name: audacity-noise-reduction
title: "Noise Reduction profile and residue preview"
description: "Sample stationary noise, tune attenuation and preview the audio that would be removed."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Noise Reduction", "Get Noise Profile", "Residue"]
sources:
  - title: "Audacity Manual · Noise Reduction"
    url: "https://manual.audacityteam.org/man/noise_reduction.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Noise Reduction profile and residue preview

The first pass learns the noise spectrum. The second processes a new selection, including any signal sharing those frequencies.

1. Select noise alone, at least 2048 samples and preferably several representative seconds. Open `Effect > Noise Removal and Repair > Noise Reduction`.

2. Click `Get Noise Profile`. The dialog closes. Keep the same sample rate for both passes. Select the target including noisy passages and reopen the same effect.

3. Start with `Noise reduction (dB)` around 6 dB. Increasing `Sensitivity` classifies more of the signal as noise.

![Get Noise Profile Noise only · Residue Discarded signal · Reduce Retained signal](./assets/diagram.svg)

4. Use `Residue` and `Preview` to hear what will be discarded. If it contains recognizable notes or consonants, lower sensitivity or attenuation.

5. Raise `Frequency smoothing (bands)` a few bands to soften isolated musical artifacts. Return to `Reduce` before `Apply`, or the result will be the removed material.
