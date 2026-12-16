---
name: after-effects-match-plate-grain
title: "Match Grain sampling and output modes"
description: "Sample noise from a reference layer, account for existing grain and apply the result across the frame."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Match Grain", "noise", "compositing", "sampling"]
sources:
  - title: "Apply Noise and Grain effects in After Effect"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/noise-grain-effects.html"
---

# Match Grain sampling and output modes

Compare texture at full resolution and 100% magnification after the insert’s size and focus are settled.

1. Keep the source plate and insert in one composition. If the insert is scaled, precompose it with all transforms inside so the grain is added at delivery size.

2. On the insert apply `Effect > Noise & Grain > Match Grain`. Set **Noise Source Layer** to the original clip. Start in **Viewing Mode > Preview**.

![Noise texture · Plate · Clean insert · Matched](./assets/diagram.svg)

3. Move the preview region onto a flat midtone. Compare with a similarly bright area of the plate. If automatic sampling picks textured edges, switch to manual sampling and place samples on even patches.

4. Raise **Compensate for Existing Noise** for an insert that already carries grain. Under **Tweaking**, adjust **Size** before **Intensity** so the grain scale matches first.

5. Set **Viewing Mode > Final Output** to process the whole frame. Step through a few frames to compare the moving noise on both sides of the seam.

![Clean insert  /  Grain across both layers](./assets/preview.png)
