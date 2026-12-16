---
name: affinity-photo-channel-mixer
title: "Channel Mixer output weights and swaps"
description: "Remix source components into individual outputs, swap red and blue or drive alpha from color."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Channel Mixer", "RGB", "Alpha", "Red output", "Green output", "Blue output"]
sources:
  - title: "Affinity Photo 2 · Channel Mixer adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_channelMixer.html"
  - title: "Affinity Photo 2 · Applying adjustments"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_applying.html"
---

# Channel Mixer output weights and swaps

Remix source components into individual outputs, swap red and blue or drive alpha from color.

1. Choose **Layer > New Adjustment Layer > Channel Mixer**. The first menu selects a color model independently of the document. The second sets a single **Output Channel**.

2. Each slider weights an input component for this output. In RGB, weights adding to 100% with zero **Offset** preserve the level of a neutral input for that output.

![Channel Mixer output weights and swaps · Red output · Green output · Blue output](./assets/controls.svg)

3. To swap red and blue, set red output to 0% red and 100% blue. Set blue output to 100% red and 0% blue. Keep green output at its defaults and green contributions to both others at zero.

4. **Offset** raises or lowers the selected output overall. Choose **Alpha** as the output to turn source channel contrast into a transparency change.
