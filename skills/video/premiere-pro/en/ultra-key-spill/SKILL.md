---
name: premiere-pro-ultra-key-spill
title: "Ultra Key: Matte Generation, Cleanup and Spill Suppression"
description: "Sample the key color, inspect alpha coverage and separate edge cleanup from spill correction."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Ultra Key", "green screen", "spill suppression", "alpha", "matte"]
sources:
  - title: "Apply and customize Ultra Key effect in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/effects-and-transitions-library/apply-and-customize-chromakey-using-the-ultra-key-effect.html"
  - title: "Ultra Key effect parameters in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/effects-and-transitions-library/ultra-key-effect-parameters.html"
  - title: "Tutorial: Green Screen in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2016/12/29/green-screen-in-premiere-pro"
---

# Ultra Key: Matte Generation, Cleanup and Spill Suppression

Matte controls determine transparency. Spill suppression removes residual key color from retained pixels.

1. Put the background on V1 and green-screen footage on V2. Press **Shift+7** and apply **Video Effects > Keying > Ultra Key** to V2.

2. Press **Shift+5** for **Effect Controls**. Sample a representative screen area with **Key Color**, avoiding shadows. Set **Output > Alpha Channel**.

![Read the alpha matte](./assets/matte.svg)

3. Under **Matte Generation** increase **Tolerance** to include similar colors. **Pedestal** suppresses background noise. Adjust **Shadow** to restore dark foreground areas that became translucent.

4. The background should read black and the subject white, with gray on soft edges. In **Matte Cleanup** start **Choke 1–3** and **Soften 1–2**. Back off if fine strands disappear.

5. Return **Output** to **Composite**. In **Spill Suppression** adjust **Desaturate** and **Range** until the green rim recedes. Alternate a dark and light V1 background to spot halos.

![Green screen to composite](./assets/before-after.png)
