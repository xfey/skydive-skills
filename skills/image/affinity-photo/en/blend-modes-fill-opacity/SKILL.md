---
name: affinity-photo-blend-modes-fill-opacity
title: "Blend modes, neutral values and Fill Opacity"
description: "Predict Multiply, Screen and Difference from channel values and adjust the special eight modes with Fill Opacity."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Blend Mode", "Fill Opacity", "Hard Mix", "Multiply", "Screen", "Difference"]
sources:
  - title: "Affinity Photo 2 · Layer blending"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerBlendModes.html"
  - title: "Affinity Photo 2 · Layer blend ranges"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Blend modes, neutral values and Fill Opacity

Predict Multiply, Screen and Difference from channel values and adjust the special eight modes with Fill Opacity.

1. Select the upper layer in **Layers** and choose **Blend Mode**. With the Move Tool active, press **⌥⇧M** (**Alt+Shift+M**) for **Multiply**. For opaque normalized RGB channels the result is `A*B`, so white leaves the lower value unchanged.

2. **Screen** with **⌥⇧S** (**Alt+Shift+S**) computes `1-(1-A)*(1-B)`. Black is neutral. The diagram compares the same two inputs at full opacity.

![Blend modes, neutral values and Fill Opacity · Multiply · Screen · Difference](./assets/controls.svg)

3. Use **Difference** with **⌥⇧E** (**Alt+Shift+E**) to inspect alignment. Equal values cancel to black. Nonzero absolute differences reveal changed pixels or displaced edges. This mode is unavailable in LAB16.

4. For **Hard Mix**, open the cog **Blend Options > Fill Opacity**. Compare reducing fill with fading the finished result via **Opacity**. Fill also has special behavior in Color Burn, Linear Burn, Color Dodge, Add, Vivid Light, Linear Light and Difference.
