---
name: audition-reverb
title: "Convolution Reverb and Studio Reverb returns"
description: "Choose an impulse or a synthesized decay and balance the return independently of the dry signal."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Convolution Reverb", "Studio Reverb", "Bus"]
sources:
  - title: "How to apply reverb effects with Adobe Audition  | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/reverb-effects.html"
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
---

# Convolution Reverb and Studio Reverb returns

One reverb bus gives multiple tracks a shared room sound. Each track’s send controls how much signal enters it.

1. Insert `Reverb > Convolution Reverb` in a bus Effects Rack. Choose **Impulse** or load a recorded impulse response to reproduce its reflections.

2. Set **Pre-Delay** to separate the direct attack from the room. **Room Size** changes apparent scale. **Damping LF/HF** shortens the corresponding part of the tail.

![Convolution Reverb · Impulse response · Studio Reverb · Adjustable decay · Parallel return · Dry + wet bus](./assets/diagram.svg)

3. For a lighter real-time effect choose `Reverb > Studio Reverb`. **Decay** sets tail length, **Diffusion** sets reflection density and **Stereo Width** spreads the return.

4. For parallel use, set convolution **Mix** fully wet or Studio **Dry** to zero and **Wet** to the desired return level. Keep the source output routed to **Mix**.

5. Route a post-fader send to the bus so the reverb input follows track fades. Lower the bus fader to reduce the combined return.
