---
name: davinci-resolve-color-slice-density
title: "ColorSlice center, density and subtractive saturation"
description: "Shift the weighting of seven overlapping hue sectors and separate density changes from hue rotation."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["ColorSlice", "Density", "Den.Depth", "Skin"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3129–3134"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3129"
---

# ColorSlice center, density and subtractive saturation

ColorSlice combines six color vectors and a dedicated Skin slice. Each slice blends into its neighbors, so adjacent adjustments can affect the same pixels.

1. On Color (**Shift+6**), open `ColorSlice`. Hold a slice’s Highlight icon to see its selection. The bright central line marks the hue with the greatest weight.

2. Drag `Center` within its fixed sector to target a different input hue. `Hue` rotates the selected output color while keeping the sampling center in place.

3. Adjust `Density` to change the luminance of saturated colors. Use `Saturation` for subtractive color intensity. Compare the waveform and vectorscope to distinguish the two.

![Input weighting, output hue and luminance effects of each slice control](./assets/diagram.svg)

4. The global `Den.Depth` controls how strongly density affects brighter areas. Global Hue, Saturation and Density affect all slices.

5. Use the slice reset to clear only that vector. For spatial isolation add a Power Window on the same corrector.
