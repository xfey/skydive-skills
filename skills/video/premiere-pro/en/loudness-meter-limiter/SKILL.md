---
name: premiere-pro-loudness-meter-limiter
title: "Loudness Meter and Hard Limiter: Integrated LUFS and True Peak"
description: "Place the meter after limiting, calculate a gain adjustment from integrated loudness and check true peak independently."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["LUFS", "Hard Limiter", "Loudness Meter", "true peak", "mastering"]
sources:
  - title: "Apply audio effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "Apply Loudness Meter to tracks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/apply-loudness-meter-to-a-track.html"
  - title: "Measure track loudness in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/measure-the-loudness-of-your-track.html"
  - title: "Edit Loudness Meter settings in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/edit-loudness-meter-settings.html"
---

# Loudness Meter and Hard Limiter: Integrated LUFS and True Peak

Integrated LUFS measures the program over time. Maximum dBTP measures reconstructed peaks. The example uses −14 LUFS and −1 dBTP as separate reference values.

1. Press **Shift+6** for **Audio Track Mixer**. Leave **Mix** at **0 dB**, expand **Show/Hide Effects and Sends**, and insert **Amplitude and Compression > Hard Limiter** on Mix.

2. Double-click the limiter. Start at **Maximum Amplitude −2 dB** and **Input Boost 0 dB**. In the next slot add **Special > Loudness Meter** so it reads the limited signal.

![Measure after limiting](./assets/chain.svg)

3. In meter **Settings** choose **LUFS**, **Target Loudness −14** and **Maximum True Peak −1**. These set references. Reset the meter and play the full sequence once without looping.

4. Estimate gain in dB as target LUFS minus measured **Integrated** LUFS. From −17 to −14 try **+3 dB** of Input Boost. Reset and replay because limiting reduces the actual increase.

5. If maximum true peak exceeds the specification, lower the ceiling and remeasure. Heavy limiting can cause pumping. Measure the encoded file as lossy compression can introduce new peaks.

![Separate average and peak targets](./assets/measure.svg)
