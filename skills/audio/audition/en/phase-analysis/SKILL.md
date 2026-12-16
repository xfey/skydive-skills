---
name: audition-phase-analysis
title: "Phase Meter and Automatic Phase Correction"
description: "Distinguish polarity inversion from a channel offset and align stereo recordings."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Phase Meter", "Automatic Phase Correction", "Polarity"]
sources:
  - title: "Use Audition to analyze phase, frequency, & amplitude | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# Phase Meter and Automatic Phase Correction

A polarity reversal mirrors a waveform vertically. Delay shifts it horizontally and affects different frequencies by different angles.

1. Play a stereo passage with `Window > Phase Meter` open. +1 indicates matching channels, near zero weak correlation and −1 opposite polarity for matching material.

2. Compare both channels at a shared attack in Waveform. For an inverted copy, isolate one channel with its ruler button before `Effects > Invert`.

![Opposite polarity · Correlation −1 · Time offset · Channel delay · Aligned copies · Correlation +1](./assets/diagram.svg)

3. For displaced attacks open `Effects > Noise Reduction/Restoration > Automatic Phase Correction`. Enable **Global Time Shift** and adjust the channel shifts for a constant delay.

4. For drift use **Auto Align Channels**. Smaller **Time Resolution** processes shorter intervals. Slower **Responsiveness** favors accuracy.

5. Enable **Auto Center Panning** only when the stereo balance should also move toward center. Compare a mono sum for loss of shared material.
