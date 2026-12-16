---
name: ableton-live-multiband-dynamics
title: "Multiband Dynamics and OTT-style compression"
description: "Shape quiet and loud regions independently in each band using Below and Above thresholds."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Multiband Dynamics", "OTT", "Upward Compression"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#multiband-dynamics"
---

# Multiband Dynamics and OTT-style compression

OTT-style processing combines upward compression below a low threshold with downward compression above a high threshold in multiple bands.

1. Load `Multiband Dynamics` from Audio Effects. Set `Low` and `High` crossover frequencies and use each band’s `Solo` to hear its range.

2. Drag a block edge horizontally for its threshold. **⌘-drag** (**Ctrl+drag**) links bands. **⌥-drag** (**Alt+drag**) moves both thresholds of one band.

3. Drag inside the left `Below` block upward to lift low levels. Downward movement expands them instead. Double-click to reset the ratio.

![Output level versus input](./assets/diagram.svg)

4. Drag inside the right `Above` block downward to compress peaks. Upward movement expands them. The gap between thresholds passes unchanged by those ratios.

5. Switch **T/B/A** for timing or lower/upper settings. `Time` scales attack and release together. `Amount` scales overall dynamics processing.
