---
name: premiere-pro-lumetri-rgb-curves
title: "Lumetri RGB Curves: Master Contrast and Channel Balance"
description: "Read input and output levels, shape an S-curve and adjust individual channels in a tonal range."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["Lumetri Color", "RGB Curves", "contrast", "channel balance"]
sources:
  - title: "Adjust color with RGB curves in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/correct-color-using-rgb-curves.html"
  - title: "Adjust basic color correction in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
---

# Lumetri RGB Curves: Master Contrast and Channel Balance

The horizontal axis is input and the vertical axis is output. The straight diagonal passes every value unchanged.

1. Select a clip and open **Window > Lumetri Color > Curves > RGB Curves**. Choose the white master curve to modify all channels together.

2. Click the diagonal to add points. Shadows lie at the lower left and highlights at the upper right. Drag upward to brighten or downward to darken the sampled input range.

3. Lower a shadow point and raise a highlight point for an S-curve. Steeper sections increase local contrast. Flat sections compress tonal separation.

![Mapping input levels to output levels](./assets/controls.svg)

4. Select red, green or blue. Raising a channel adds its color. Lowering it shifts toward cyan, magenta or yellow respectively. Anchor adjacent tones with extra points.

5. **Cmd-click** (Windows **Ctrl-click**) a point to remove it. Read **Window > Lumetri Scopes > Parade (RGB)** for channel clipping and neutral alignment.
