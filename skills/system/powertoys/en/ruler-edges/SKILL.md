---
name: powertoys-ruler-edges
title: "Calibrate Screen Ruler edge detection"
description: "Measure through shadows or gradients and choose between a frozen and live sample."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Screen Ruler", "Edge detection", "Pixel tolerance"]
sources:
  - title: "Screen Ruler · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/screen-ruler"
---

# Calibrate Screen Ruler edge detection

Measure through shadows or gradients and choose between a frozen and live sample.

1. Open **PowerToys Settings > Screen Ruler**. With continuous capture off the ruler samples a single frame. Turn it on to follow changing edges at higher resource cost.

2. Use **Win+Ctrl+Shift+M**, then **Ctrl+2**. Position the cross inside a uniform patch and observe where the lines stop.

3. **Pixel tolerance for edge detection** ranges from 0 to 255. A higher value accepts more variation, allowing lines to cross subtle shadows.

![Low tolerance — Earlier stop → Wheel up — +15 per notch → High tolerance — Cross shadows](./assets/diagram.svg)

4. Scroll up to raise the threshold by 15 per notch or down to lower it. Reduce tolerance if the line passes the intended boundary.

5. **Per color channel edge detection** tests each channel against the limit separately. With it off, the ruler compares the sum of channel differences to the limit.
