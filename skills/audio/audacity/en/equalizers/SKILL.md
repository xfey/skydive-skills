---
name: audacity-equalizers
title: "Filter Curve EQ, speech rolloff and Graphic EQ"
description: "Shape a custom response with movable points, recall speech rolloff or adjust fixed bands."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Filter Curve EQ", "Graphic EQ", "Low rolloff for speech", "High-Pass Filter"]
sources:
  - title: "Audacity Manual · Filter Curve EQ"
    url: "https://manual.audacityteam.org/man/filter_curve_eq.html"
  - title: "Audacity Manual · Graphic EQ"
    url: "https://manual.audacityteam.org/man/graphic_eq.html"
  - title: "Audacity Manual · High-Pass Filter"
    url: "https://manual.audacityteam.org/man/high_pass_filter1.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Filter Curve EQ, speech rolloff and Graphic EQ

A curve places changes at chosen frequencies. Graphic sliders distribute gain around fixed centers.

1. Open `Effect > EQ and Filters > Filter Curve EQ`. Click `Flatten` for a 0 dB baseline. Add anchors on either side of the band to preserve adjacent frequencies.

2. Click the curve to add a point. Drag horizontally for frequency and vertically for gain. Drag it outside the graph to remove it.

3. Open `Presets & settings > Factory Presets > Low rolloff for speech` for a speech starting curve. Adjust the low end to avoid thinning wanted fundamentals.

![Filter Curve EQ Anchor · dip · anchor · Speech rolloff Reduce bass · Graphic EQ Fixed bands](./assets/diagram.svg)

4. For a defined cutoff and slope use `High-Pass Filter` in the same EQ group. Increasing slope rejects more energy below cutoff.

5. `Graphic EQ` uses fixed bands. Move adjacent sliders together for a broad shelf. Positive gains consume peak headroom even if the rest stays flat.
