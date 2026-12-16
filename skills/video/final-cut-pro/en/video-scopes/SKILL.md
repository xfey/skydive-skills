---
name: final-cut-pro-video-scopes
title: "Waveform, RGB Parade and vectorscope"
description: "Read exposure, channel balance and chroma on separate displays."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Video Scopes", "IRE", "vectorscope"]
sources:
  - title: "Apple · Display video scopes"
    url: "https://support.apple.com/guide/final-cut-pro/display-video-scopes-ver761cad58/mac"
  - title: "Apple · Waveform monitor display options"
    url: "https://support.apple.com/guide/final-cut-pro/waveform-monitor-display-options-ver761c9d9d/mac"
  - title: "Apple · Vectorscope display options"
    url: "https://support.apple.com/guide/final-cut-pro/vectorscope-display-options-ver761c9f95/mac"
  - title: "Apple · Detect out-of-gamut colors"
    url: "https://support.apple.com/guide/final-cut-pro/detect-out-of-gamut-colors-vera31558f71/mac"
---

# Waveform, RGB Parade and vectorscope

A waveform preserves horizontal image position. A vectorscope plots hue by direction and saturation by radius.

1. Open `View > Show in Viewer > Video Scopes` (**⌘7**). Pick a layout above the scopes, then use each scope’s settings menu to choose its display.

2. On Waveform choose Luma. In SDR, 0 and 100 IRE mark reference black and white. A flat trace at a limit can indicate clipping.

![SDR signal displays · Luma · IRE / RGB Parade / Vectorscope](./assets/diagram.svg)

3. Choose RGB Parade. Compare corresponding regions of a known neutral area across channels. A higher blue trace indicates excess blue there.

4. Use **⌃⌘V** for the vectorscope. Neutrals gather near the center. Use the skin tone indicator for hue direction independently of brightness.

5. In the viewer’s `View > Range Check` choose Luma, Saturation or All to locate excursions against the project color space.
