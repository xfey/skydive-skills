---
name: gimp-curves
title: "Curves anchors, slope and channel sampling"
description: "Place points from image tones and isolate corrections with fixed anchors."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Curves", "S curve", "RGB", "Control points", "Contrast"]
sources:
  - title: "GIMP 3.0 — Curves"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-curves.html"
  - title: "GIMP 3.0 — Levels"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-levels.html"
---

# Curves anchors, slope and channel sampling

Horizontal position is input, vertical position is output. A steeper segment expands local contrast.

`Colors > Curves`

1. Choose Value or a color channel. Click in the image to locate its tone along the graph.
2. **Shift**-click the image to add a point on the current channel. **Cmd**-click (Windows/Linux **Ctrl**-click) adds points across channels.
3. On an 8-bit readout leave **128 → 128** fixed. Try **64 → 54** and **192 → 202** for an S curve.

![Identity · S curve · Blue channel](./assets/diagram.svg)

4. In Blue, lowering a point adds yellow relative to the other channels. Pin unaffected tonal regions near the diagonal.
5. Inspect both endpoints for flat sections and clipping. Reset just the selected channel to undo its curve while keeping the others.
