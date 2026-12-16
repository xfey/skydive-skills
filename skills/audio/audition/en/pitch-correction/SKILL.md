---
name: audition-pitch-correction
title: "Spectral Pitch Display and pitch correction"
description: "Trace a fundamental, draw local pitch offsets or tune monophonic material to a scale."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Manual Pitch Correction", "Automatic Pitch Correction", "Spectral Pitch Display"]
sources:
  - title: "Applying Manual Pitch Correction effect while using the waveform editor | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/manual-pitch-correction-effect.html"
  - title: "Time and pitch manipulation effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/time-pitch-manipulation-effects.html"
---

# Spectral Pitch Display and pitch correction

In Spectral Pitch Display, bright blue traces the fundamental, warm colors show overtones and green traces the correction.

1. In Waveform click **Spectral Pitch Display** on the options bar. Right-drag the vertical ruler to zoom. Set gridlines in **Spectral Displays > Pitch Display**.

2. Choose `Effects > Time and Pitch > Manual Pitch Correction`. Set **Reference Channel** to the clearest pitch. The correction applies equally to all channels.

![Spectral pitch · Fundamental and partials · Manual correction · Yellow envelope · Corrected pitch · Green trace](./assets/diagram.svg)

3. Drag **Adjust Pitch** for a constant offset or add keyframes to the yellow waveform envelope. Bracket one note with neutral points. Enable **Spline Curves** for smoother transitions.

4. Try **Pitch Curve Resolution** 2048 or 4096 for voice. **Apply** renders the manual correction. **Automatic Pitch Correction** also works live in a multitrack rack.

5. In automatic mode choose **Scale** and **Key**, or **Chromatic** for the nearest semitone. **Sensitivity** of 50 cents catches notes within half a semitone. Slower **Attack** preserves vibrato.
