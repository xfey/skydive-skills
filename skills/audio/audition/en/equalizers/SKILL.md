---
name: audition-equalizers
title: "Parametric Equalizer bands and FFT Filter curves"
description: "Set pass filters, shelves and bell widths or draw an irregular spectral response."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Parametric Equalizer", "FFT Filter", "High Pass", "Q"]
sources:
  - title: "Use filter & equalizer effects with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/filter-equalizer-effects.html"
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# Parametric Equalizer bands and FFT Filter curves

Read frequency horizontally and gain vertically. A shelf settles at a gain offset while a pass filter continues rolling off.

1. Open `Effects > Filter and EQ > Parametric Equalizer`. Enable **HP** or **LP** and set cutoff and slope in dB per octave. HP attenuates below cutoff, LP above.

2. Use **L** and **H** for low and high shelves. Switch their slope from 6 to 12 dB per octave for a tighter transition.

![HP · LP · Pass the middle band · Q and width · Higher Q · narrower cut · FFT Filter · Custom curve](./assets/diagram.svg)

3. Enable bands **1–5**. Drag horizontally for **Frequency** and vertically for **Gain**. **Constant Q** scales bandwidth with center frequency. **Constant Width** keeps the Hz span fixed.

4. Try **Q** 1–10 for shaping. For a band solo, isolate the range with **Solo** in Multiband Compressor. Bypass the compressor to hear the EQ cut in context.

5. For multiple irregular cuts choose `Filter and EQ > FFT Filter`. Add points and switch **Spline Curves** on to round corners. A larger **FFT Size** resolves finer bands at the expense of time detail.
