---
name: ableton-live-auto-filter
title: "Auto Filter cutoff modulation"
description: "Combine resonant filtering, stereo LFO movement and level-driven envelope sweeps."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Auto Filter", "LFO", "Envelope"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#auto-filter"
---

# Auto Filter cutoff modulation

In `Audio Effects > Auto Filter`, cutoff is the reference position for both oscillator and envelope modulation.

1. Select a filter type. Move `Freq` to position the cutoff and raise `Res` to emphasize frequencies near it. Low-pass attenuates highs, high-pass attenuates lows.

2. Set LFO waveform and `Rate` in Hz or beat divisions. Raise LFO amount to widen the sweep.

3. `Phase` offsets equal-rate left and right oscillators. At **180°** one sine reaches its peak as the other reaches its trough. `Spin` offsets their rates.

![What moves the cutoff?](./assets/diagram.svg)

4. Set the signed `Envelope` amount for direction and depth. Short attack follows transients quickly. Release controls the return as input falls.

5. Expand the sidechain and enable `External` to drive the envelope from another track. Filter motion follows that source while the device processes its own input.
