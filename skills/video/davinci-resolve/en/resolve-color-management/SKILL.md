---
name: davinci-resolve-resolve-color-management
title: "Resolve Color Management input, timeline and output transforms"
description: "Assign source color spaces for mixed cameras and control automatic or custom transforms to a delivery space."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["RCM", "DaVinci YRGB Color Managed", "DWG", "Input Color Space"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 224–245"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=224"
---

# Resolve Color Management input, timeline and output transforms

RCM normalizes sources into a common working space before grading and maps the result to the chosen output afterward.

1. Press **Shift+9** → `Color Management > Color science > DaVinci YRGB Color Managed`. Automatic color management exposes simplified SDR and HDR choices.

2. For explicit control disable `Automatic color management`, choose `Color processing mode > Custom` and set `Timeline color space` to **DaVinci WG/Intermediate**.

3. In the Media Pool select matching non-RAW sources, right-click → `Input Color Space`. Match the recorded gamut and transfer function. Use the project default for untagged clips only when it matches.

![Camera log input through DWG Intermediate to Rec.709 output](./assets/diagram.svg)

4. For SDR mastering set `Output color space` to **Rec.709 Gamma 2.4**. This changes the rendered signal. Deliver color space tags describe the signal to a player.

5. Remove redundant camera-to-working or working-to-display CSTs. If a LUT expects another space, transform into and back out of that space around the LUT.
