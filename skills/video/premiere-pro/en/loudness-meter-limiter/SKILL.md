---
name: premiere-pro-loudness-meter-limiter
title: "Master a web mix to −14 LUFS with a true-peak check"
description: "Place a meter after the limiter, measure the whole program and adjust gain using the integrated reading."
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

# Master a web mix to −14 LUFS with a true-peak check

This delivery calls for **−14 LUFS integrated** and **≤ −1 dBTP**. Use the client’s numbers for other destinations.

1. Press **Shift+6** for **Audio Track Mixer**. Leave **Mix** at **0 dB**, expand **Show/Hide Effects and Sends**, and insert **Amplitude and Compression > Hard Limiter** on Mix.
2. Double-click the limiter. Start at **Maximum Amplitude −2 dB** and **Input Boost 0 dB**. In the next slot add **Special > Loudness Meter** so it reads the limited signal.

![Measure after limiting](./assets/chain.svg)

3. In meter **Settings** choose **LUFS**, **Target Loudness −14** and **Maximum True Peak −1**. These set references. Reset the meter and play the full sequence once without looping.
4. If **Integrated** reads −17 LUFS, try **+3 dB** of Input Boost. Reset and replay the whole program. Limiting can make the change smaller than 3 LU.
5. Read the true-peak maximum separately. If it exceeds −1 dBTP, lower the ceiling and remeasure. If drums pump, tame those hits upstream before adding more gain. Check the encoded file for overshoot.

![Separate average and peak targets](./assets/measure.svg)
