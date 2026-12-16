---
name: logic-pro-chromaglow
title: "ChromaGlow drive, bypass band and filter order"
description: "Choose a saturation model and control which frequencies enter it or bypass it unchanged."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["ChromaGlow", "Drive", "Bypass Below", "Saturation"]
sources:
  - title: "Apple · Logic Pro · ChromaGlow controls"
    url: "https://support.apple.com/guide/logicpro/chromaglow-controls-lgcp0a30400b/mac"
---

# ChromaGlow drive, bypass band and filter order

ChromaGlow generates harmonics according to model, style and input level on Apple silicon Macs with M1 or later.

1. Insert `Audio FX > Distortion > ChromaGlow`. Choose Retro Tube or Modern Tube for tube behavior, Magnetic for tape, Squeeze for compressor coloration or Analog Preamp for preamp drive.

2. `Style` changes with Model. Magnetic’s Colorful engages its transformer component. Clean removes it. Squeeze offers Soft Press and Hard Press.

3. Set `Level In` and raise `Drive` while watching the saturation display. Lower `Level Out` to compare at similar output level.

![Low frequencies bypass saturation](./assets/diagram.svg)

4. Enable `Bypass Below` and set the crossover frequency. The low band passes through unchanged. A Low Cut would remove low-frequency energy instead.

5. Set Low Cut or High Cut to `Pre` to change what drives saturation or `Post` to filter the resulting harmonics. Reduce `Mix` for parallel blending.
