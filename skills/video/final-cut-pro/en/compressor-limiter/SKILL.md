---
name: final-cut-pro-compressor-limiter
title: "Compressor gain reduction and Limiter ceiling"
description: "Control sustained dynamics before catching brief peaks."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Compressor", "Limiter", "True Peak"]
sources:
  - title: "Apple · Adjust audio effects"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-audio-effects-verb71ca9ce/mac"
  - title: "Apple · Compressor controls"
    url: "https://support.apple.com/guide/final-cut-pro-logic-effects/compressor-controls-lgex931a1d54/mac"
  - title: "Apple · Limiter"
    url: "https://support.apple.com/guide/final-cut-pro-logic-effects/limiter-lgex931a007e/mac"
---

# Compressor gain reduction and Limiter ceiling

Compressor reduces changes above a threshold by a ratio. Limiter constrains the final peak level.

1. From Effects (**⌘5**) apply `Compressor` and then `Limiter` to the same component. In the Audio inspector open each effect’s Controls.

2. In Compressor turn Auto Gain off. Try **3:1** and lower Threshold for 3–6 dB of gain reduction on stronger phrases. At steady state 9 dB over becomes 3 dB over.

![Static level response · Threshold / 3:1 ratio / Peak ceiling](./assets/diagram.svg)

3. Try 10 ms Attack and 100 ms Release. Faster attack tames transients. Lengthen release if gain pumps between words. Match the bypass level with Make Up.

4. In Limiter choose Precision and enable True Peak Detection. Set Output Level to the delivery ceiling. Lookahead lets limiting begin before the peak.
