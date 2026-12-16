---
name: logic-pro-region-fades
title: "Fade curves, crossfades and speed ramps"
description: "Shape region transitions with the Fade tool and switch level ramps to tape-style speed changes."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Fade Tool", "Speed Up", "Slow Down", "Crossfade"]
sources:
  - title: "Apple · Logic Pro · Create fades on audio regions"
    url: "https://support.apple.com/guide/logicpro/create-fades-on-audio-regions-lgcpf7c0ee6c/mac"
  - title: "Apple · Logic Pro · Edit fades"
    url: "https://support.apple.com/guide/logicpro/edit-fades-lgcpf7c0cd53/mac"
---

# Fade curves, crossfades and speed ramps

An audio region edge can fade its level or ramp its playback speed. Both use the same duration field.

1. Choose the Fade tool from the Tracks area Tool menu (**T**). Drag across a region start or end. The horizontal span sets fade length.

2. Drag the curve itself to bend the response. In `Region inspector > More` enter `Fade In`, `Fade Out` and `Curve` for numeric edits.

3. Drag across the join of adjacent audio regions for a crossfade. In the inspector select `X` for a crossfade or `EqP` for equal power with less midpoint loss on unrelated material.

![Transition shapes](./assets/diagram.svg)

4. Switch the `Fade In` label to `Speed Up` for a rising pitch and speed at the entrance. Switch `Fade Out` to `Slow Down` for a falling stop.

5. Lengthening a speed ramp spreads the change over more audio. Control-click the fade area and choose `Remove Fade` to clear it.
