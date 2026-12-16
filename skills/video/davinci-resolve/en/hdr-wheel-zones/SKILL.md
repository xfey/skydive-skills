---
name: davinci-resolve-hdr-wheel-zones
title: "HDR Color Wheels range boundaries and falloff"
description: "Position overlapping shadow and highlight ranges in stops and soften their transitions against the input histogram."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["HDR", "Zones", "Exposure", "Falloff"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3077–3100"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3077"
---

# HDR Color Wheels range boundaries and falloff

The HDR palette works on SDR and HDR grades. Its Zones graph places **18% gray at 0 stops**. One stop represents a doubling or halving of light.

1. On Color (**Shift+6**), open `HDR Color Wheels` and display the Zones graph. Use **Global** for overall exposure. Click a zone’s range icon to preview affected pixels in color against black.

2. **Max Range** acts below its boundary. Default Shadow extends down from **+1**. **Min Range** acts above it. Light extends up from **−1**.

3. Drag a boundary over the input histogram. If Specular starts above the brightest occupied bin, its wheel has no pixels to adjust.

![Shadow and Light overlap from −1 to +1 stops around middle gray](./assets/diagram.svg)

4. Increase `Falloff` to soften the transition. **0** makes the transition abrupt. Adjust zone Exposure and Saturation separately while observing Waveform.

5. Hiding a zone removes its controls from the wheel bank. Disable it in the Zones sidebar to exclude the correction from rendering.
