---
name: affinity-photo-displace-maps
title: "Displace map sources and offset methods"
description: "Load displacement from a file or lower layers and control its scale, direction and tonal limits."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Displace", "Distort", "Sobel", "Map", "Negative", "Positive"]
sources:
  - title: "Affinity Photo 2 · Displace"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_displace.html"
  - title: "Affinity Photo 2 · Layer blend ranges"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerBlendRanges.html"
---

# Displace map sources and offset methods

Load displacement from a file or lower layers and control its scale, direction and tonal limits.

1. Choose **Layer > New Live Filter Layer > Distort > Displace** on the content to warp. Set **Load Method** before loading the map.

2. Use **Sobel 3x3 intensity offset** for lightness-based variation or **Red/Green offset** for displacement controlled by two separate color channels.

![Displace map sources and offset methods · Map · Negative · Positive](./assets/controls.svg)

3. Choose **Load Map From File** for an external texture or **Load Map From Layers Beneath** for the underlying design. Clear **Scale To Fit** to preserve the map’s native dimensions.

4. Negative **Strength** shifts pixels upward and positive values downward. To confine the distortion to certain tones, edit **Blend Options** on the filter layer and lower unwanted ranges.
