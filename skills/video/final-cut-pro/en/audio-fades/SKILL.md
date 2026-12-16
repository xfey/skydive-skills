---
name: final-cut-pro-audio-fades
title: "Fade handles, curves and audio crossfades"
description: "Smooth an audio edit using hidden source handles or overlapping expanded audio."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Crossfade", "fade handles", "media handles"]
sources:
  - title: "Apple · Fade audio in and out"
    url: "https://support.apple.com/guide/final-cut-pro/fade-audio-in-and-out-ver39580fed/mac"
  - title: "Apple · Crossfade audio"
    url: "https://support.apple.com/guide/final-cut-pro/crossfade-audio-ver66d503b23/mac"
---

# Fade handles, curves and audio crossfades

Fade handles shape clip ends independently of the main volume line.

1. Hover over the waveform’s top corners and drag a fade handle inward. **⌃-click** the handle to select Linear, S-curve, +3 dB or −3 dB.

2. The default +3 dB curve fades in quickly and finishes slowly. Linear changes at a constant rate. Listen at the midpoint for a level dip or bump.

![Overlapping gain curves · Outgoing / Incoming / Overlap](./assets/diagram.svg)

3. Select adjacent clips and use `Modify > Adjust Audio Fades > Crossfade` (**⌥T**). Extra media beyond the cut supplies the overlap.

4. For asymmetric timing expand audio with **⌃S**, overlap the edges manually and drag each fade handle separately. The picture cut remains fixed.
