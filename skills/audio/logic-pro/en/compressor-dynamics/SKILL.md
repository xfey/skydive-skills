---
name: logic-pro-compressor-dynamics
title: "Compressor threshold, ratio and envelope"
description: "Estimate gain reduction from threshold and ratio, then tune attack, release and parallel mix."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Compressor", "Ratio", "Knee", "Attack", "Release"]
sources:
  - title: "Apple · Logic Pro · Compressor main parameters"
    url: "https://support.apple.com/guide/logicpro/compressor-main-parameters-lgcead9636ef/mac"
  - title: "Apple · Logic Pro · Compressor output parameters"
    url: "https://support.apple.com/guide/logicpro/compressor-output-parameters-lgcec5af48de/mac"
---

# Compressor threshold, ratio and envelope

The transfer curve describes settled levels. Attack and Release determine how quickly the gain follows that curve.

1. Insert `Audio FX > Dynamics > Compressor`. Select a circuit model, set `Auto Gain` to Off and `Mix` to 100% while setting dynamics.

2. With a hard knee, an input 12 dB above Threshold at 4:1 settles 3 dB above threshold. The gain reduction is 9 dB before Make Up.

3. Soften `Knee` on models that expose it for a gradual transition. A shorter Attack clamps transients sooner. A longer one lets more onset through.

![Transfer above threshold](./assets/diagram.svg)

4. Shorten Release for quicker recovery between peaks. Increase it if the meter rebounds on each low-frequency cycle. `Auto` adapts release to the signal.

5. Use `Make Up` to match the bypass level. Reduce `Mix` to blend uncompressed transients with the compressed signal inside the same insert.
