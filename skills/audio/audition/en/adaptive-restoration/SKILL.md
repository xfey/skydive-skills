---
name: audition-adaptive-restoration
title: "Adaptive Noise Reduction, DeNoise and DeReverb"
description: "Choose live restoration for a moving floor, broadband noise or excessive room decay."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Adaptive Noise Reduction", "DeNoise", "DeReverb"]
sources:
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# Adaptive Noise Reduction, DeNoise and DeReverb

A changing floor and the decaying reflections after each attack need different controls.

1. In `Window > Effects Rack` choose **Clip Effects** for one recording or **Track Effects** for recordings sharing the same room. Insert from **Noise Reduction/Restoration**.

2. Start **Adaptive Noise Reduction** playback on background alone. The opening seconds inform its estimate. Set **Reduce Noise By** for depth and **Noisiness** for the estimated proportion of noise.

![Adaptive · Follow a moving floor · DeNoise · Broadband floor · DeReverb · Shorten reflections](./assets/diagram.svg)

3. **Fine Tune Noise Floor** shifts the estimate. Lower **FFT Size** for brief disturbances. Increase **Broadband Preservation** if material surrounding a detected band thins out.

4. For **DeNoise**, choose **Processing Focus** by where the noise sits. Raise **Amount** from zero. The real-time slot needs no captured print.

5. For **DeReverb**, loop a phrase ending and adjust **Amount** (0–100%) against the tail. Use **Auto Gain** or output gain for a level-matched bypass comparison.
