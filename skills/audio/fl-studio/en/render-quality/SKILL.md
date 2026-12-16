---
name: fl-studio-render-quality
title: "Render quality, bit depth and dithering"
description: "Set the project sample rate, offline interpolation and final 16-bit noise shaping."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Resampling", "Dithering", "Bit depth", "HQ for all plugins"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · Audio settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/envsettings_audio.htm"
---

# Render quality, bit depth and dithering

1. Set `Options > Audio settings > Sample rate` before opening `File > Export > Wave file` (**⌘R**, **Ctrl+R**). The project rate determines the WAV sample rate.

2. Select 32-bit float for intermediate processing and headroom, 24-bit integer for high-resolution PCM or 16-bit integer when required for delivery. Fixed-point peaks must stay within full scale.

3. Under Quality choose Resampling. Higher Sinc point counts up to 512 improve interpolation on pitched Sampler and Audio Clip playback at a cost in render time. Live interpolation is set separately.

![Interpolation → Sinc resampling · 32-bit float → Further processing · 16-bit final → Dither once](./assets/diagram.svg)

4. HQ for all plugins enables higher quality modes in supporting plugins. Check individual third-party oversampling options for processors with their own offline settings.

5. Use Dithering once on final reduction to 16-bit WAV to decorrelate quantization error. Leave it off for floating-point intermediates or when a final limiter already applies dither.
