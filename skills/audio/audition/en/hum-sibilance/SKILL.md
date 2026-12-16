---
name: audition-hum-sibilance
title: "DeHummer harmonics and DeEsser detection"
description: "Remove a harmonic series with fixed notches or compress a band only when sibilance crosses threshold."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["DeHummer", "DeEsser", "Harmonics"]
sources:
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# DeHummer harmonics and DeEsser detection

Hum creates regularly spaced peaks. Sibilance forms intermittent bursts of high-frequency energy.

1. Open `Effects > Noise Reduction/Restoration > DeHummer`. Set **Frequency** to the measured fundamental, often 50 or 60 Hz. Use **Output Hum Only** to hear the rejected signal.

2. Raise **Q** to narrow cuts. Set **Gain**, **Number of Harmonics** and **Harmonic Slope** to follow the actual peaks. Disable the solo output.

![Hum · 50 · 100 · 150 Hz · DeHummer · High Q · narrow cuts · DeEsser · Detection band](./assets/diagram.svg)

3. For transient hiss on consonants, use `Effects > Amplitude and Compression > DeEsser`. Enable **Output Sibilance Only** and sweep **Center Frequency**.

4. Narrow **Bandwidth** until vowels drop out of the monitor. Turn the monitor off and lower **Threshold** until **Gain Reduction** responds on consonants.

5. **Multiband** reduces the sibilant band. **Broadband** lowers the full signal when that band triggers compression.
