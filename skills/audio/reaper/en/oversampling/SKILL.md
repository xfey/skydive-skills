---
name: reaper-oversampling
title: "Chain and FX instance oversampling"
description: "Raise processing rates for nonlinear FX and predict the effective rate when two settings overlap."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Oversampling", "FX instance", "Chain", "Sample rate"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 340"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=340"
  - title: "Cockos · REAPER User Guide 7.86 · p. 117"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=117"
---

# Chain and FX instance oversampling

1. Stop playback, open a track’s `FX` window and select a processor. Right-click its name for `FX instance oversampling` and `Chain oversampling`.

2. To target one nonlinear processor, choose `FX instance oversampling > Oversample up to 88.2k/96k`. At 44.1 or 48 kHz this doubles its processing rate.

3. A higher processing rate can reduce audible aliasing from distortion or saturation. Compare at matched level and monitor CPU cost in `View > Performance Meter`.

![48 kHz project • higher setting wins](./assets/diagram.svg)

4. Choose `Chain oversampling` to raise the rate for every processor in the chain. REAPER uses the higher of its chain and instance settings for each FX.

5. At 48 kHz a 96 kHz chain with a 192 kHz instance runs that instance at 192 kHz. A plug-in’s own internal oversampling is a separate setting and can add more processing.

6. Restart playback after changing chain rates. Select `No oversampling` at both levels to return to the project rate. The render sample rate remains a separate output choice.
