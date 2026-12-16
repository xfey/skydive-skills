---
name: logic-pro-space-designer
title: "Space Designer impulse response and return timing"
description: "Load a sampled space, separate predelay from IR offset and shape the tail on a wet return."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Space Designer", "Impulse Response", "Predelay", "Aux"]
sources:
  - title: "Apple · Logic Pro · Use impulse responses"
    url: "https://support.apple.com/guide/logicpro/use-impulse-responses-lgcef2af4d05/mac"
  - title: "Apple · Logic Pro · Use global controls"
    url: "https://support.apple.com/guide/logicpro/use-global-controls-lgcee0be400c/mac"
  - title: "Apple · Logic Pro · Use output controls"
    url: "https://support.apple.com/guide/logicpro/use-output-controls-lgcece95b995/mac"
---

# Space Designer impulse response and return timing

Convolution uses an impulse response (IR) to impose the reflection pattern of a space on the input.

1. Send tracks to a free bus. On its aux choose `Audio FX > Reverb > Space Designer`. Set `Dry` to −∞ and use Wet for the effect level.

2. Select `Sampled IR` and choose `IR Sample > Load IR & Init` to load a file and reset envelopes. `Synthesized IR` generates a response internally.

3. Increase `Predelay` to delay the complete wet response. Increasing `IR Offset` skips the beginning of the response and removes some early reflections.

![Delay versus skipped reflections](./assets/diagram.svg)

4. Shorten `Length` for a shorter response. In `Volume Env` lower the end level or bring the decay forward to attenuate late energy.

5. Use output EQ to filter the reverb without changing the source. Source sends set the individual contributions. The aux fader changes the whole return.
