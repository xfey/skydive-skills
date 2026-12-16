---
name: affinity-photo-curves-levels
title: "Curves, Levels and channel endpoints"
description: "Set clipping thresholds, remap output limits and place curve nodes directly from sampled pixels."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Picker", "LAB", "Levels", "Curves", "Alpha"]
sources:
  - title: "Affinity Photo 2 · Curves adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_curves.html"
  - title: "Affinity Photo 2 · Levels adjustment"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Adjustments/adjustment_levels.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Curves, Levels and channel endpoints

Set clipping thresholds, remap output limits and place curve nodes directly from sampled pixels.

1. In Photo use **⌘L** (**Ctrl+L**) for **Levels**. Hold **⌥** (**Alt**) while dragging **Black Level** or **White Level** to preview clipping. Adjust **Gamma** for midtones.

2. Raise **Output Black Level** to lift the darkest result or lower **Output White Level** to cap highlights. Crossing the input endpoints inverts the scale.

![Curves, Levels and channel endpoints · Levels · Curves · Alpha](./assets/controls.svg)

3. Press **⌘M** (**Ctrl+M**) for **Curves**. Choose **Master**, an RGB, LAB or CMYK component, or **Alpha** for opacity. The adjustment model can differ from the document model.

4. With **Picker**, drag upward on a sampled RGB tone to lighten it. Lower a shadow node and lift a highlight node for an S curve. Develop’s Curves omits model selection, Alpha and Picker.
