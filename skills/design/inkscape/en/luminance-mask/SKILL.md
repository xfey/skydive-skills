---
name: inkscape-luminance-mask
title: "Luminance masks and inverse masks"
description: "Use brightness and transparency to control partial visibility."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Set Mask", "Set Inverse Mask", "Power mask", "Luminance"]
sources:
  - title: "Inkscape · Guide · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 source · lpe-powermask.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powermask.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Luminance masks and inverse masks

Use brightness and transparency to control partial visibility.

1. Place a mask above the target and select both. Use **Object → Mask → Set Mask**. Group the lower artwork first for a single shared mask.

2. In a luminance mask opaque white reveals, black hides and gray partially reveals. Mask alpha multiplies luminance. Fully transparent areas hide the target.

![Luminance masks and inverse masks · Luminance · Masked result · Inverse mask](./assets/controls.svg)

3. Use a white-to-black gradient for a continuous fade. A clip only uses geometry, so the same gradient inside a clip shape gives a hard boundary.

4. Choose **Set Inverse Mask (LPE)** for the reversed effect. Edit **Power mask** in Path Effects or use **Object → Mask → Release Mask** to recover the mask object.
