---
name: photoshop-metallic-type-styles
title: "Layer styles for metallic type with Gradient Overlay and Bevel & Emboss"
description: "Control the width of reflected bands, the depth of the bevel and the scale of editable effects."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Layer Style, gold text, Bevel & Emboss, Gradient Overlay]
sources:
  - title: "Layer style effects and options in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/layer-style-effects-and-options-overview.html"
  - title: "Scale layer effects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/scale-layer-effects.html"
  - title: "金属字，用ps制作黄金质感的金属文字 - 金属字 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2018/146436.html"
---

# Layer styles for metallic type with Gradient Overlay and Bevel & Emboss

Set the bevel size relative to the narrowest stroke. Leave enough flat area between the two bevels for the reflected band.

1. Keep the **Type (T)** layer live. Choose `Layer > Layer Style > Gradient Overlay`. Set **Linear**, **90°**, **Scale 100%**.
2. Click the gradient. Place **#75421A**, **#FFE69B**, **#98581B**, **#FFF3C2** at **0, 45, 53, 100%**. The close pair creates a hard reflection.

![Metal reflection · Linear ramp, Paired stops, Beveled edges](./assets/diagram.svg)

3. Enable **Bevel & Emboss > Inner Bevel**. **Depth** controls relief strength, **Size** its width and **Soften** the edge transition. For a 40 px stroke try **160%**, **7 px**, **1 px** respectively.
4. Disable **Use Global Light** for independent lighting. Try **Screen** highlights and **Multiply** shadows. After resizing type use `Layer > Layer Style > Scale Effects` with the same scale factor.

![Layer Style · Gradient Overlay, Inner Bevel, Soften](./assets/settings.svg)
