---
name: ableton-live-sampler-zones
title: "Sampler layers and Simpler conversion"
description: "Map multiple samples by key, velocity and selection position and cycle layers with Round Robin."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Sampler", "Zones", "Round Robin", "Simpler"]
sources:
  - title: "Ableton · Live 12 · Live Instrument Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-instrument-reference/#sampler"
---

# Sampler layers and Simpler conversion

Use Simpler for a warped or sliced sample. Sampler’s Zone Editor maps several source samples across a single instrument.

1. Right-click Simpler’s title and choose `Simpler → Sampler` to transfer a preset. Sampler cannot reproduce Simpler’s Warp or Slice behavior.

2. Open `Zone` in Sampler and drag samples into the layer list. Switch to `Key` to drag note boundaries per layer.

3. Use `Vel` for dynamic layers and `Sel` for the sample selector. A layer responds where the incoming values satisfy all three zones.

![Layer selection in Sampler](./assets/diagram.svg)

4. Use `Auto Select` to highlight matching layers as you play. `Lin/Pow` switches zone fades between linear and constant power.

5. Enable `RR` to cycle layers sharing a key zone on consecutive triggers. Disable it to return to simultaneous layering.
