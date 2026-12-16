---
name: davinci-resolve-dynamic-exposure-trim
title: "Color keyframes for dynamic and static exposure trims"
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

# Color keyframes for dynamic and static exposure trims

**Dynamic** keyframes interpolate a correction over time. A **Static** keyframe switches values at a frame boundary. An independent corrector keeps the base grade constant.

1. On `Color` (**Shift+6**) add a serial node with **Option+S** (Windows **Alt+S**). In `Scopes > Waveform` locate a consistent midtone reference, e.g. **60 IRE** on an SDR scale.
2. Open `Keyframes`. Park on the last stable bright frame and right-click this node’s `Corrector` row → `Add Dynamic Keyframe`. Leave the correction neutral. Repeat at the first stable dark frame.

![The correction rises only between the two marked frames](./assets/ramp.svg)

3. At the second diamond lift the `Gamma` master wheel until the reference returns near **60 IRE**. Use **[** and **]** to jump between keys and compare the same patch.
4. Right-click a diamond → `Change Dynamic Attributes`. Start controls acceleration after the key, End controls the approach. For a step change choose `Add Static Keyframe` on the Corrector row.

![The wall waveform before and after compensating for the passing cloud](./assets/levels.svg)
