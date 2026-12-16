---
name: ableton-live-hybrid-reverb
title: "Hybrid Reverb engine routing"
description: "Route convolution and algorithmic reverb in series or parallel and distinguish Blend from Dry/Wet."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Hybrid Reverb", "Convolution", "Algorithm"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#hybrid-reverb"
---

# Hybrid Reverb engine routing

Hybrid Reverb combines a sampled impulse response (IR) with a synthesized tail. Its routing selector changes what reaches the algorithm.

1. Load the device from Audio Effects. Set `Predelay` for the gap before the reverb and select an IR in the convolution section.

2. Select `Convolution` or `Algorithm` to work on one engine at a time. `Blend` is inactive in these modes.

3. In `Serial` the convolution output feeds the algorithm. At **0/100** the algorithmic output still carries the IR’s influence.

![Convolution and algorithm paths](./assets/diagram.svg)

4. In `Parallel` both engines receive input independently. Sweep `Blend` from **100/0** for convolution alone to **0/100** for algorithm alone.

5. Adjust `Decay` for tail length. Use `Dry/Wet` to mix the combined reverb with the original or set **100%** on a return.
