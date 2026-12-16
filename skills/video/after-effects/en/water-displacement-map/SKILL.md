---
name: after-effects-water-displacement-map
title: "Displacement Map channels and source sampling"
description: "Precompose a control layer and map channel values to signed displacement on each axis."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Displacement Map", "Fractal Noise", "channel mapping", "luminance"]
sources:
  - title: "Apply Distort effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
  - title: "Apply Noise and Grain effects in After Effect"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/noise-grain-effects.html"
---

# Displacement Map channels and source sampling

A channel value near 50% is neutral. Black and white produce opposite shifts up to the maximum displacement set for each axis.

1. Use separate target and control layers. Match their frame dimensions for direct alignment. For a generated map create a composition-sized solid with **Cmd+Y** (Windows **Ctrl+Y**).

2. For an animated map apply `Effect > Noise & Grain > Fractal Noise`. In **Transform** disable **Uniform Scaling** to control horizontal and vertical detail independently. Animate **Evolution** to vary the texture.

![Vertical displacement · Source · Luminance map · Result](./assets/diagram.svg)

3. Precompose generated effects and masks with **Shift+Cmd+C** (Windows **Shift+Ctrl+C**), moving all attributes inside. Hide the control layer. The precomp makes the processed pixels available when sampling the source.

4. On the target apply `Effect > Distort > Displacement Map`. Set **Displacement Map Layer** to the control source. Choose **Luminance** for grayscale or different RGB channels to drive each axis independently.

5. Try **Max Horizontal Displacement 0** and **Max Vertical Displacement 5–20 px** for vertical shifts only. Negative limits reverse direction. **Wrap Pixels Around** samples the opposite edge when pixels cross the frame.

![No displacement  /  Vertical displacement](./assets/preview.png)
