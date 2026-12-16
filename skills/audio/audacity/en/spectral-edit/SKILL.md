---
name: audacity-spectral-edit
title: "Spectral selection, notches and shelves"
description: "Bound a time-frequency region and choose a filter by the number and position of frequency limits."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Spectral Selection", "Spectral Delete", "Spectral Edit Multi Tool", "Spectral Edit Parametric EQ", "Spectral Edit Shelves"]
sources:
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity Manual · Spectral Selection Toolbar"
    url: "https://manual.audacityteam.org/man/spectral_selection_toolbar.html"
  - title: "Audacity Manual · Spectral Edit Multi Tool"
    url: "https://manual.audacityteam.org/man/spectral_edit_multi_tool.html"
  - title: "Audacity Manual · Spectral Edit Parametric EQ"
    url: "https://manual.audacityteam.org/man/spectral_edit_parametric_eq.html"
  - title: "Audacity Manual · Spectral Edit Shelves"
    url: "https://manual.audacityteam.org/man/spectral_edit_shelves.html"
  - title: "Audacity Manual · Spectral Delete"
    url: "https://manual.audacityteam.org/man/spectral_delete.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Spectral selection, notches and shelves

A rectangle isolates a tone in time and frequency. Ordinary Cut or Delete still edits the full audio bandwidth.

1. In the track menu choose `Spectrogram` and enable spectral selection in `Spectrogram Settings`. Drag across time and frequency. Shift-drag a horizontal edge to keep the opposite frequency fixed.

2. Open `View > Toolbars > Spectral Selection Toolbar`. Set `Low and High Frequencies` around a tone, for example 59–61 Hz. The center is the geometric mean.

3. Under `Effect > Spectral Tools`, `Spectral Edit Multi Tool` cuts a notch between bounds. Extend to 0 Hz for high-pass or to Nyquist for low-pass.

![Time × frequency 59–61 Hz · Two bounds Notch · Open low end High-pass](./assets/diagram.svg)

4. For a partial cut use `Spectral Edit Parametric EQ` with two finite bounds and negative `Gain (dB)`. `Spectral Edit Shelves` gives a low or high shelf with one open end.

5. `Spectral Delete` removes the band. At 44.1 kHz a lower bound below about 100 Hz can remove everything below the upper edge. Use the notch for mains hum and select harmonics separately.
