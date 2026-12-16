---
name: logic-pro-parallel-compression
title: "Parallel compression on a shared aux"
description: "Blend a compressed bus return with dry tracks and distinguish send level from return gain."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Parallel Compression", "Aux", "Bus", "Compressor"]
sources:
  - title: "Apple · Logic Pro · Route audio via send effects"
    url: "https://support.apple.com/guide/logicpro/route-audio-via-send-effects-lgcp8ea0091c/mac"
  - title: "Apple · Logic Pro · Create mix subgroups"
    url: "https://support.apple.com/guide/logicpro/create-mix-subgroups-lgcp8e8310ed/mac"
  - title: "Apple · Logic Pro · Compressor output parameters"
    url: "https://support.apple.com/guide/logicpro/compressor-output-parameters-lgcec5af48de/mac"
---

# Parallel compression on a shared aux

A parallel path keeps the source outputs active. Routing their outputs directly to a bus instead produces an inline subgroup.

1. In the Mixer (**X**) leave the source `Output` assignments in place. In each `Sends` slot choose the same unused bus. Logic creates an aux with that bus as its input.

2. Choose `Post Fader` or `Post Pan` so level rides reach the compressor. Route the aux output to the same mix destination as the dry path.

3. On the aux choose `Audio FX > Dynamics > Compressor`. Set `Mix` to 100% wet. Lower Threshold until the meter shows reduction on the intended attacks.

![Dry output and compressed return](./assets/diagram.svg)

4. Raise a send to drive that source harder into compression. Raise the aux fader to add more compressed signal without changing detector level.

5. For time alignment choose `Logic Pro > Settings > Audio > General > Compensation > All` so aux and output processing are included.
