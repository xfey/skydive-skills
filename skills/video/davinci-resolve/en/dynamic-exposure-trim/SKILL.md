---
name: davinci-resolve-dynamic-exposure-trim
title: "Smooth a mid-shot exposure change with dynamic keyframes"
description: "Animate only one corrector and use a waveform reference to hold exposure through a light change."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [dynamic keyframes, exposure, waveform, Color]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 148 · Keyframing in the Color Page"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Smooth a mid-shot exposure change with dynamic keyframes

When a cloud passes, match a fixed wall near the subject across the shot. Use a separate node so an overall balance adjustment stays editable.

1. On `Color` balance the brighter end first. Add a serial node with **Option+S** (Windows **Alt+S**). Name it **Cloud**. In `Scopes > Waveform` note the bright wall level, for example **60 IRE** on an SDR scale.
2. Open `Keyframes`. Park on the last stable bright frame and right-click this node’s `Corrector` row → `Add Dynamic Keyframe`. Leave the correction neutral. Repeat at the first stable dark frame.

![The correction rises only between the two marked frames](./assets/ramp.svg)

3. At the second diamond lift the `Gamma` master wheel until the wall returns near **60 IRE**. Use **[** and **]** to jump between keys and compare the same patch.
4. If the light fades slowly at first, right-click the first diamond → `Change Dynamic Attributes` and try `Start Dissolve` **2**. For a brief dip halfway, add a middle dynamic key and correct that frame.

![The wall waveform before and after compensating for the passing cloud](./assets/levels.svg)
