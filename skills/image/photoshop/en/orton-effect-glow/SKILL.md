---
name: photoshop-orton-effect-glow
title: "Orton glow with Gaussian Blur and clipped Levels"
description: "Blend a softly focused, high-contrast copy into a sharp landscape and mask the glow away from fine detail."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Orton effect, glow, landscape, Gaussian Blur, Levels]
sources:
  - title: "Create and manage clipping masks in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "Apply and manage Smart Filters in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/smart-filters/apply-and-manage-smart-filters.html"
  - title: "Give Your Photo A Dreamy Look Using The Orton Effect - Shutter...Evolve"
    url: "https://www.shutterevolve.com/give-your-photo-a-dreamy-look-using-the-orton-effect/"
  - title: "Photoshop Secret How to Create a Dreamy Orton Effect - Shutter...Evolve"
    url: "https://www.shutterevolve.com/photoshop-secrets-create-an-orton-effect/"
---

# Orton glow with Gaussian Blur and clipped Levels

Backlit trees and misty ridges work well. Blur determines how far light spreads. Opacity determines how much detail shows through.

1. Duplicate the photo with **Cmd+J** (Windows **Ctrl+J**). For a layered image, stamp the visible result at the top with **Shift+Option+Cmd+E** (Windows **Shift+Alt+Ctrl+E**) instead. Name it **Glow**.
2. Choose `Layer > Smart Objects > Convert to Smart Object`, then `Filter > Blur > Gaussian Blur`. Try **15–30 px** for a 24 MP image. Small leaves should merge into soft patches while the canopy remains distinct.
3. Add `Layer > New Adjustment Layer > Levels` above Glow. Clip it to Glow with **Option+Cmd+G** (Windows **Alt+Ctrl+G**) or `Layer > Create Clipping Mask`. Start with RGB **Input Levels 35 / 1.00 / 215** to restore contrast lost to blur.

![Clipped Levels affect only the blurred Smart Object above the sharp base](./assets/stack.svg)

4. Leave Glow on **Normal** and lower its **Opacity** to **10–20%**. Try **28%** to see the spread clearly. The illustration exaggerates it at **40%**. Double-click **Gaussian Blur** under **Smart Filters** to resize it.
5. Select Glow and click **Add Layer Mask**. Paint black at **20–40% Flow** on this layer mask over foreground branches or lettering. Painting on the Smart Filters mask would leave the clipped contrast adjustment visible.

![The input levels squeeze the blurred tonal range while the output endpoints stay put](./assets/levels.svg)

![Illustrated mountain light before and after a stronger Orton blend](./assets/before-after.png)
