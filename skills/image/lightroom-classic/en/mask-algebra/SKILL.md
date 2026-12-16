---
name: lightroom-classic-mask-algebra
title: "Masking with Add, Subtract, Intersect and Invert"
description: "Masking combines multiple selection components under one set of local adjustments."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Masking", "Add", "Subtract", "Intersect"]
sources:
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# Masking with Add, Subtract, Intersect and Invert

**Shift+W** opens **Develop > Masking**. Start with **Subject** or **Sky**. Press **O** to see the overlay and **Shift+O** to cycle its color.

1. Select the mask group and choose **Add > Brush** to include missed areas. **Subtract > Brush** cuts holes. Both strokes belong to the same adjustment group.

2. Open **… > Intersect Mask With** or hold **Option** (Windows **Alt**) to expose Intersect. Choose **Luminance Range** to retain only qualifying tones inside the current result.

![Add · A ∪ B · Subtract · A − B · Intersect · A ∩ B](./assets/controls.svg)

3. **Invert** on a component reverses that one input. **Invert Mask** on the group reverses the combined result. **Duplicate and Invert Mask** creates a second group for separate adjustments.

4. Hide the overlay with **O** and adjust Exposure on the parent. Use **Create New Mask** when another area needs its own sliders. Double-click the mask name to label its purpose.
