---
name: davinci-resolve-delta-keyer-hair
title: "Delta Keyer thresholds, Garbage Matte and Solid Matte"
description: "Clean uneven green screen edges with separate garbage and solid mattes while keeping soft alpha detail."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fusion, Delta Keyer, green screen, garbage matte, hair]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Visual Effects Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 109 · Matte Nodes"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Delta Keyer thresholds, Garbage Matte and Solid Matte

Threshold adjusts the entire key. **Garbage Matte** forces unwanted regions transparent. **Solid Matte** restores opacity locally without hardening fine edges.

1. Select the green-screen `MediaIn1` in `Fusion` (**Shift+5**). Press **Shift+Space** → `Delta Keyer`. Drag the `Background Color` eyedropper to representative green near the subject. View the keyer with **1**.
2. Show Alpha in the viewer. In `Matte > Threshold` raise the low end just enough to clear the background, then lower the high end to fill the body. Preserve gray at translucent edges.

![Black background, white core and translucent gray hair](./assets/matte.svg)

3. Draw a `Polygon` around unwanted foreground detail. Hold **Option** (Windows **Alt**) and drag its output onto Delta Keyer and choose `Garbage Matte`. Animate the shape if it approaches the subject.
4. Draw a second tight mask around a hole in the opaque core and connect to `Solid Matte`. Keep it inside the silhouette throughout the shot. Return the viewer to RGB.
5. Feed the keyed result into the green foreground of `Merge` and the new plate into yellow background. Connect Merge to `MediaOut1`. Toggle between dark and bright plates to expose fringes.

![Garbage subtracts the stand and Solid fills a pinhole](./assets/masks.svg)
