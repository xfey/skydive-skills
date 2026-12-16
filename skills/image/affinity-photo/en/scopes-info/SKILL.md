---
name: affinity-photo-scopes-info
title: "Scope traces, histogram and fixed samplers"
description: "Compare lightness by position, channel balance, hue distribution and numerical readings at fixed points."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Scope", "Histogram", "Info", "Intensity Waveform", "RGB Parade", "Vectorscope"]
sources:
  - title: "Affinity Photo 2 · Scope panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/scopePanel.html"
  - title: "Affinity Photo 2 · Info panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/infoPanel.html"
  - title: "Affinity Photo 2 · Histogram panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/histogramPanel.html"
---

# Scope traces, histogram and fixed samplers

Compare lightness by position, channel balance, hue distribution and numerical readings at fixed points.

1. Open **Window > Scope** in Photo. **Intensity Waveform** preserves horizontal position and plots brightness vertically. **Histogram** counts pixels at each value without preserving their positions.

2. **RGB Waveform** overlays the components. **RGB Parade** separates them side by side. Compare the relative heights of a neutral area to locate a channel imbalance.

![Scope traces, histogram and fixed samplers · Intensity Waveform · RGB Parade · Vectorscope](./assets/controls.svg)

3. On **Vectorscope**, angle indicates hue and distance from center indicates saturation. **Gain** brightens the trace without changing image data.

4. In **Window > Info**, drag a target icon onto the image to pin its reading. Use the panel menu’s **Add New Sampler** for a second location. Drag a fresh target from the same row to reposition it. Set a sampler’s color model independently to compare RGB with total ink.
