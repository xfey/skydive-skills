---
name: capture-one-curve-channels
title: "RGB, Luma and individual channel curves"
description: "A point on Curve maps an input tone along the bottom to an output value on the vertical axis."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Curve", "Luma", "RGB", "Red Channel"]
sources:
  - title: "The Curve tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002612118-The-Curve-tool-overview"
  - title: "Improving contrast without altering saturation in the Curve tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002604017-Improving-contrast-without-altering-saturation-in-the-Curve-tool"
  - title: "Correcting color casts in the Curve tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002612498-Correcting-color-casts-in-the-Curve-tool"
---

# RGB, Luma and individual channel curves

A point on **Curve** maps an input tone along the bottom to an output value on the vertical axis.

1. Open **Adjust > Curve**. Click the diagonal to add points or place them with the curve picker in the Viewer. Points above the diagonal lift values, points below lower them.

2. On **RGB**, lower a point near the first quarter and lift one near the third. The steeper middle section increases contrast and can also intensify saturation.

![RGB · S curve (Saturation may rise) · Luma · S curve (Preserve saturation) · Red channel (Up red · down cyan)](./assets/controls.svg)

3. To preserve saturation, reset the RGB move and draw the S on **Luma**. Anchor the midpoint to keep that tone fixed. Leaving both curves active compounds contrast.

4. On **R / G / B**, lifting adds red, green or blue. Lowering shifts toward cyan, magenta or yellow respectively. Pin adjacent tones to limit the change.
