---
name: final-cut-pro-channel-eq
title: "Channel EQ bands, Q and analyzer"
description: "Use the spectrum display to separate rumble, resonances and broad tonal balance."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Channel EQ", "high-pass filter", "analyzer"]
sources:
  - title: "Apple · Adjust audio effects"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-audio-effects-verb71ca9ce/mac"
  - title: "Apple · Channel EQ controls"
    url: "https://support.apple.com/guide/final-cut-pro-logic-effects/channel-eq-controls-lgex92fd757d/mac"
  - title: "Apple · Enhance audio"
    url: "https://support.apple.com/guide/final-cut-pro/enhance-audio-verc1fab873/mac"
---

# Channel EQ bands, Q and analyzer

Frequency chooses the center of a bell. Gain sets the cut or boost. Higher Q narrows its bandwidth.

1. Select the audio component, open Effects (**⌘5**) and search for `Channel EQ`. Apply it, then click Controls beside the effect in the Audio inspector.

2. Enable Analyzer and play the clip. Turn on the leftmost low-cut band for rumble. For speech try 70 Hz at 12 dB per octave and adjust to preserve vocal weight.

![Equal cut depth at two Q values · Broad · Q 1 / Narrow · Q 4](./assets/diagram.svg)

3. Drag a bell horizontally to the resonance and down to attenuate it. Try Q around 4 for a narrow cut or near 1 for broad shaping.

4. Use a high shelf for a gradual treble tilt. Match output gain when comparing bypass to avoid judging a level change as extra clarity.
