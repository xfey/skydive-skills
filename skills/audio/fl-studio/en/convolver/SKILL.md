---
name: fl-studio-convolver
title: "Fruity Convolver impulse shaping"
description: "Edit an impulse’s decay, equalization and wet balance on an insert or return."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Convolver", "Impulse response", "Reverb"]
sources:
  - title: "Image-Line · Fruity Convolver Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Convolver.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Fruity Convolver impulse shaping

1. Press **F9** and choose `Effect slot > Fruity Convolver`. Click Browse impulses and drag an impulse file from the Browser onto the Impulse editor.

2. Enable Normalize for more consistent levels when changing responses. Set Dry to zero on a dedicated return and use Wet for the processed level.

3. Select the Volume envelope in the Impulse editor. Right-click to add points and drag them down toward the tail to reduce late reflections.

![Impulse → Room decay · Volume envelope → Shorten tail · Wet return → Shaped response](./assets/diagram.svg)

4. Open the Impulse Equalizer, draw the desired curve and raise EQ to blend toward the equalized impulse. Low-frequency attenuation reduces bass buildup in the decay.

5. Input stereo separation acts before convolution. Wet stereo separation narrows or widens only the processed response. Turn right toward mono and left for greater separation.
