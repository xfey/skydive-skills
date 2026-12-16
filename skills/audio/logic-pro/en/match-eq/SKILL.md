---
name: logic-pro-match-eq
title: "Match EQ learning and correction depth"
description: "Learn two spectra, derive their difference and scale or invert the resulting curve."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Match EQ", "Reference Learn", "Current Learn", "Smoothing"]
sources:
  - title: "Apple · Logic Pro · Match EQ parameters"
    url: "https://support.apple.com/guide/logicpro/match-eq-parameters-lgcef1edbd51/mac"
  - title: "Apple · Logic Pro · Use Match EQ"
    url: "https://support.apple.com/guide/logicpro/use-match-eq-lgcef1edc5c5/mac"
---

# Match EQ learning and correction depth

Match EQ compares average spectral balance. The reference is the desired spectrum and Current is the signal being processed.

1. Insert `Audio FX > EQ > Match EQ` on the destination channel. Drag the reference audio file onto `Reference Learn` to analyze it offline.

2. Click `Current Learn` and play a comparable span of the destination. Stop learning after the span. Only one Learn button can collect audio at a time.

3. Click `EQ Curve Match`. Where Current is louder than Reference, the correction cuts. Where it is quieter, the curve boosts.

![Spectral difference at one frequency](./assets/diagram.svg)

4. Raise `Smoothing` to remove narrow ripples caused by individual notes. Reduce `Apply` for partial transfer, such as 50% for half the calculated dB correction.

5. `Apply` above 100% exaggerates the correction. Negative values invert peaks and dips. Toggle Match to compare the curve with flat EQ without losing the learned spectra.
