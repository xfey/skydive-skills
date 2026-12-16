---
name: obs-studio-noise-suppression
title: "RNNoise and Speex suppression"
description: "Choose a voice denoiser, adjust Speex attenuation and place suppression before level detection."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Noise Suppression", "RNNoise", "Speex"]
sources:
  - title: "Noise Suppression Filter"
    url: "https://obsproject.com/kb/noise-suppression-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# RNNoise and Speex suppression

Suppression reduces background noise during speech as well as pauses. A gate alone passes the background whenever it opens.

1. Open the mic menu in `Audio Mixer`, choose `Filters` and use + to add `Noise Suppression`. Apply it to the isolated mic to keep music outside speech processing.

2. Under `Method` select `RNNoise (good quality, more CPU usage)` for speech-oriented processing. This mode has no Speex level slider and can alter sustained musical tones.

3. For lower CPU cost select `Speex (low CPU usage, low quality)`. `Suppression Level` spans −60 to 0 dB. More negative values request stronger reduction. Start near −20 dB for a steady fan.

![Speech waveforms before and after denoising with the Speex reduction slider](./assets/diagram.svg)

4. Raise the value toward zero if quiet consonants break up. More suppression cannot recover peaks already clipped at the input.

5. Place suppression above a gate or expander. Measure the remaining idle level before setting the next threshold, since the detector now sees a lower floor.
