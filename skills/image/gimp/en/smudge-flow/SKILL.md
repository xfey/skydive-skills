---
name: gimp-smudge-flow
title: "Smudge flow and local blur"
description: "Mix nearby colors, introduce foreground pigment or soften detail locally."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Smudge", "Starting color", "Dragged color", "Local blur", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Smudge"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-smudge.html"
  - title: "GIMP 3.0 — Blur/Sharpen"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-convolve.html"
---

# Smudge flow and local blur

Smudge transports color along a stroke. Blur averages nearby pixels without directional transport.

`Tools > Paint Tools > Smudge` · **S**

1. At **Flow 0** drag from the color to be carried into neighboring pixels. Increase rate for stronger transfer.
2. Raise flow to introduce foreground color. Start a new stroke to pick up a different initial sample.
3. Use the option preventing erasure when pulling near a transparent edge. It limits loss of alpha.

![Starting color · Dragged color · Local blur](./assets/diagram.svg)

4. For directionless softening switch to `Tools > Paint Tools > Blur/Sharpen` (**Shift+U**) and choose blur.
5. Use short passes with low rate. Switch to sharpening sparingly because repeated sharpening exaggerates noise and halos.
