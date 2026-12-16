---
name: audacity-plot-spectrum
title: "Plot Spectrum and FFT resolution"
description: "Read tonal peaks, choose the FFT length and compare spectra from different selections."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Plot Spectrum", "FFT", "Spectrum"]
sources:
  - title: "Audacity Manual · Plot Spectrum"
    url: "https://manual.audacityteam.org/man/plot_spectrum.html"
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Plot Spectrum and FFT resolution

The spectrum averages analysis windows across a selection. Use a spectrogram when the time of a tone matters.

1. Select a stable region and open `Analyze > Plot Spectrum`. Under `Algorithm`, choose `Spectrum` to display level against frequency.

2. Choose `Size` no larger than the sample count. FFT bin spacing = sample rate ÷ size. At 48 kHz, 1024 gives 46.9 Hz and 8192 gives 5.86 Hz.

3. Use a longer window to distinguish adjacent tones. A shorter window averages more blocks but can merge nearby peaks.

![1024 · 48 kHz 46.9 Hz / bin · 8192 · 48 kHz 5.86 Hz / bin · Harmonic series f · 2f · 3f · 4f](./assets/diagram.svg)

4. Switch from `Linear frequency` to `Log frequency` to expand the bass. Move the pointer near a spike to compare its nearest peak with the cursor frequency.

5. Change the waveform selection and click `Replot`. Keep window and size fixed for comparisons. `Export` saves the spectrum as text.
