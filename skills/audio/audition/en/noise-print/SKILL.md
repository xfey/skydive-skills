---
name: audition-noise-print
title: "Capture Noise Print and Noise Reduction (process)"
description: "Sample a steady noise floor, monitor the removed signal and balance spectral detail against transient smear."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Capture Noise Print", "Noise Reduction", "FFT"]
sources:
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Capture Noise Print and Noise Reduction (process)

A print estimates the noise floor in each frequency band. Including wanted audio teaches the processor to remove it.

1. In Waveform select at least half a second of isolated noise. Press **⇧P** (Shift+P) or choose `Effects > Noise Reduction/Restoration > Capture Noise Print`.

2. Reselect the affected passage or press **⌘A** (Ctrl+A). In the same submenu open **Noise Reduction (process)**. A saved `.fft` print requires a matching sample type.

![Capture Noise Print · Noise only · ≥ 0.5 s · Output Noise Only · Listen to the difference · Apply · Noise monitor off](./assets/diagram.svg)

3. **Noise Reduction** sets the percentage. **Reduce By** sets attenuation in dB. Start near 6 dB and increase while previewing. Shape the blue control curve to target specific frequency bands.

4. Under **Advanced**, try **FFT Size** 4096–8192 for stable tones, smaller for attacks. **Spectral Decay Rate** around 40–75% balances bubbling at low values against residual noise at high values.

5. Enable **Output Noise Only**. If speech or attacks leak through, reduce attenuation. Turn it off to hear the retained signal before **Apply**.
