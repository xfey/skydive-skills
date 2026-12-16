---
name: davinci-resolve-film-look-creator
title: "Film Look Creator color and effects blends"
description: "Separate base film response, color adjustments and spatial effects, then isolate the LUT-compatible portion."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Film Look Creator", "Studio", "Grain", "LUT"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3485–3489"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3485"
---

# Film Look Creator color and effects blends

Studio’s **Film Look Creator** combines a color transform with spatial and temporal processing. Its input and output default to the timeline color space.

1. On Color (**Shift+6**), add a serial node with **Option+S** (Windows **Alt+S**). Search `Effects` for `Film Look Creator` and drag it to the node. Choose a preset before fine-tuning.

2. Under `Color Space Overrides` match the input gamut and gamma to the signal at this node. Set output to the space expected downstream, particularly between two CSTs.

3. Start from `Clean Slate` to omit the underlying film look. `Film Look Blend` scales the base response. `Color Blend` also mixes color settings and split toning.

![Base film response, color mix and spatial effects have separate controls](./assets/diagram.svg)

4. Set `Effects Blend` to **0%** to isolate color, then increase toward **100%**. In Grain, Amount sets intensity, Size sets scale and Saturation at **0** yields monochrome grain.

5. Enable `3D LUT Compatible` before generating a LUT. Grain, bloom and frame-to-frame flicker require rendered images or live effects.
