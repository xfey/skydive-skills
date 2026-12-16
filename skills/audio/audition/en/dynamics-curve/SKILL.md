---
name: audition-dynamics-curve
title: "Dynamics Processing transfer curves and gates"
description: "Read input and output levels from the graph and shape expansion, compression and limiting."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Dynamics Processing", "Dynamics", "Auto Gate", "Expander"]
sources:
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# Dynamics Processing transfer curves and gates

On the transfer graph, horizontal position is input dB and vertical position is output dB. The diagonal passes levels unchanged.

1. Open `Effects > Amplitude and Compression > Dynamics Processing`. On **Dynamics**, reset the graph and add a point where the behavior should change.

2. Set a point at input and output −20 dB. Put the 0 dB input at −15 dB output. A 20 dB rise now yields 5 dB, a **4∶1** ratio.

![Expansion · Steep below threshold · Compression · 4 dB in → 1 dB out · Limiting · Horizontal ceiling](./assets/diagram.svg)

3. Pull the lower segment below the diagonal for downward expansion. A steep drop gates quiet material. Flatten the upper segment for limiting.

4. Under **Settings**, choose **Peak** for fast peaks or **RMS** for averaged level. Separate **Level Detector** timing from **Gain Processor** attack and release.

5. **Spline Curves** rounds transitions. For independent switches use the separate **Dynamics** effect with **Auto Gate**, **Compressor**, **Expander** and **Limiter**.
