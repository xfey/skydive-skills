---
name: gimp-exposure
title: "Exposure stops and black level"
description: "Adjust scene brightness in stops while retaining high-precision highlight data."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Exposure", "−1 stop", "Reference", "+1 stop", "Color"]
sources:
  - title: "GIMP 3.0 — Exposure"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-exposure.html"
  - title: "GIMP 3.0 — “Encoding” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-image-encoding.html"
---

# Exposure stops and black level

Exposure is a multiplier in linear light. One stop doubles or halves light values.

`Colors > Exposure`

1. For large corrections start with a floating-point image. Pick a layer and preview both dark and light regions.
2. Keep black level at zero initially. At **+1 EV**, a linear value of 0.25 becomes 0.5. At **−1 EV** it becomes 0.125.
3. Increase black level to lower a raised dark floor. Watch for shadow values collapsing against zero.

![−1 stop · Reference · +1 stop](./assets/diagram.svg)

4. Decrease exposure to reveal above-white values in floating-point data. A flat clipped source has no detail left to reveal.
5. Leave Merge Filter off when available. Place exposure below later display-contrast adjustments in the fx stack.
