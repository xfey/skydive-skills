---
name: final-cut-pro-volume-ducking
title: "Range ducking and volume keyframes"
description: "Lower a music bed for a defined interval with four editable keyframes."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Range Selection", "ducking", "volume"]
sources:
  - title: "Apple · Adjust volume"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-volume-verc1fabb77/mac"
  - title: "Apple · Keyframe audio effects"
    url: "https://support.apple.com/guide/final-cut-pro/keyframe-audio-effects-ver717f5914/mac"
  - title: "Apple · View and change audio levels"
    url: "https://support.apple.com/guide/final-cut-pro/view-and-change-audio-levels-verc1faad4f/mac"
---

# Range ducking and volume keyframes

The two outer keys retain the original level. The inner pair sets the lowered plateau.

1. Press **R** and drag over the music waveform for the required interval. Drag its horizontal volume line down. Final Cut Pro inserts boundary keyframes automatically.

2. For a starting reduction of 8 dB, use **⌃L** for a relative adjustment of −8. **⌃⌥L** sets an absolute value and replaces different starting levels.

![Four-point gain envelope · Fade down / −8 dB / Recover](./assets/diagram.svg)

3. Press **A**. Drag the first outer point earlier for a longer fade down. Move the last point later for a slower recovery. **⌥-click** the line to add a point.

4. Use **⌃A** for Audio Animation and **⇧⌘8** for audio meters. Adjust the inner pair together to change depth while keeping ramp timing.
