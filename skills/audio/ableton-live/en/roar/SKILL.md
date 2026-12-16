---
name: ableton-live-roar
title: "Roar shaper routing and modulation"
description: "Split drive stages by path, frequency or stereo component and modulate their transfer curves."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Roar", "Shaper", "Routing"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#roar"
---

# Roar shaper routing and modulation

In `Audio Effects > Roar`, `Drive` pushes the input into the shapers. Each stage has its own distortion curve and amount.

1. Start with `Single`. Drag the shaper display for `Amount`. Shift `Bias` to make the positive and negative halves respond differently.

2. `Serial` blends stage 1 with stages 1 → 2. `Parallel` uses `Blend` between independently processed versions of the same input.

3. `Multi Band` uses Low and High crossovers for three stages. `Mid Side` separates center and side processing.

![What each stage receives](./assets/diagram.svg)

4. In `Feedback` routing, process incoming and recirculated signals separately. A change to the feedback stage affects successive repeats.

5. Open `Modulation` and use `Matrix` to assign an LFO or envelope to a stage parameter. Match output with `Output` and set the overall `Dry/Wet`.
