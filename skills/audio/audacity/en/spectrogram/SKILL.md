---
name: audacity-spectrogram
title: "Spectrogram resolution, scale and contrast"
description: "Trade time detail for frequency separation and tune the visibility of quiet components."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Spectrogram Settings", "Window size", "Reassignment", "Pitch (EAC)"]
sources:
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity Manual · Spectrogram Settings"
    url: "https://manual.audacityteam.org/man/spectrogram_settings.html"
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Spectrogram resolution, scale and contrast

The horizontal axis is time, height is frequency and color represents intensity. Display adjustments leave sample levels unchanged.

1. From the track’s three-dot menu choose `Spectrogram`, then `Spectrogram Settings`. Set `Scale` to `Logarithmic` for more space in the bass or `Linear` for equal Hz intervals.

2. Under `Algorithm`, `Frequencies` shows energy bands, `Reassignment` sharpens ridges and `Pitch (EAC)` emphasizes fundamental pitch.

3. Increase `Window size` for closely spaced tones. At 48 kHz a 4096-sample window spans 85 ms with FFT bins about 11.7 Hz apart before padding.

![Short window 512 · 10.7 ms · Long window 4096 · 85.3 ms · Time-frequency box Time × frequency](./assets/diagram.svg)

4. For transients, shorten the window to 512 samples, about 11 ms. Narrow the displayed frequency limits to frame the target.

5. Raise `Gain (dB)` to brighten weak components. Increase `Range (dB)` to display a wider span of levels. Check `Enable Spectral Selection` for band editing.
