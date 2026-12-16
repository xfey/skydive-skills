---
name: premiere-pro-hsl-skin-tone
title: "Isolate skin with HSL Secondary and read hue on the vectorscope"
description: "Refine a cheek sample into a clean matte, separate a similar wall and correct a green cast locally."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["skin tone", "HSL Secondary", "vectorscope", "Lumetri", "mask"]
sources:
  - title: "Correct color using HSL Secondary Controls in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/correct-color-using-hsl-secondary-controls.html"
  - title: "Understand Lumetri Scopes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
  - title: "Create and edit multiple Lumetri Color effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Pro Tips for Stunning Color Grading — Premiere Gal"
    url: "https://premieregal.com/blog/2024/5/21/pro-tips-for-stunning-color-grading"
---

# Isolate skin with HSL Secondary and read hue on the vectorscope

Balance exposure first. On a face lit by a green reflection, the skin-tone line is a hue reference. Distance from the center indicates saturation.

1. Choose **Add Lumetri Color Effect** from the Lumetri instance menu. Open **HSL Secondary > Key > Set color** and sample a midtone cheek away from lips and shine.
2. Enable **White/Black**. Use the plus eyedropper on the shadow cheek and forehead. Narrow **H**, then exclude low-saturation walls with **S** and hot highlights with **L**.

![Cheek sample on the vectorscope](./assets/vectorscope.svg)

3. In **Refine** try **Denoise 8** and **Blur 3**. If a wood wall stays white, add a loose feathered mask to this Lumetri instance around the face.
4. Switch to **Color/Black** and open **Window > Lumetri Scopes**. Right-click and select **Vectorscope YUV**. Note the cheek cluster relative to the line between red and yellow. Disable the key preview.
5. Under **Correction** nudge **Tint** toward magenta. Toggle this effect off and on and watch the jaw through a head turn. Widen the soft HSL edges if the correction flickers.

![Local hue correction](./assets/before-after.png)
