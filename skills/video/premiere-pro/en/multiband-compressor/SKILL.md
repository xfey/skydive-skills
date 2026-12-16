---
name: premiere-pro-multiband-compressor
title: "Multiband Compressor: Crossovers, Ratio and Timing"
description: "Split audio into four bands and control each band’s dynamics before output gain and limiting."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Multiband Compressor", "crossover", "threshold", "attack", "release"]
sources:
  - title: "Apply audio effects in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "Apply effects using Audio Track Mixer"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/apply-effects-using-audio-track-mixer.html"
---

# Multiband Compressor: Crossovers, Ratio and Timing

Three crossover frequencies define four bands. Each band has independent compression, gain, solo and bypass controls.

1. Press **Shift+6** for **Audio Track Mixer**. Expand **Show/Hide Effects and Sends** and choose **Amplitude and Compression > Multiband Compressor** in a slot. Double-click its name.

2. Drag the **Crossover** markers or enter low, mid and high frequencies. **Solo** auditions a band. **Bypass** passes that band unprocessed.

3. Set **Threshold** from −60 to 0 dB and **Ratio** from 1:1 to 30:1. At 3:1, a steady 6 dB above threshold becomes 2 dB above it before makeup gain.

![Four bands and a 3 to 1 ratio](./assets/controls.svg)

4. **Attack** (0–500 ms) sets how quickly reduction engages. **Release** (0–5000 ms) sets recovery. Short attack controls transients. Very short release can produce pumping.

5. Use band **Gain** for spectral balance and **Output Gain** for the summed level. The optional **Limiter** follows output gain. Set its **Margin** for the final ceiling.
