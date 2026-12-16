---
name: affinity-photo-haze-shadow-recovery
title: "Haze Removal and Shadows / Highlights ranges"
description: "Control atmospheric depth separately from tonal recovery and exposure compensation."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Exposure Correction", "Range", "Haze Removal", "Shadows", "Highlights"]
sources:
  - title: "Affinity Photo 2 · Haze Removal"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_haze.html"
  - title: "Affinity Photo 2 · Shadows / Highlights"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_shadows_highlights.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Haze Removal and Shadows / Highlights ranges

Control atmospheric depth separately from tonal recovery and exposure compensation.

1. Duplicate a pixel layer with **⌘J** (**Ctrl+J**) before **Filters > Haze Removal**. The filter changes pixels directly. **Distance** shifts the correction deeper into the image as it increases.

2. Set **Strength** for the amount of haze removed. Use **Exposure Correction** to compensate for a brightness change produced by the filter. Blend the duplicate with its original using layer opacity.

![Haze Removal and Shadows / Highlights ranges · Haze Removal · Shadows · Highlights](./assets/controls.svg)

3. For adjustable tonal recovery choose **Layers > Live Filters > Shadows / Highlights**. Raise **Shadows Strength** to reveal dark detail and widen **Shadows Range** to include lighter tones.

4. **Highlights Strength** controls bright detail recovery. Move **Highlights Range** right to include more tones. Narrow both ranges when corrections flatten midtone contrast.
