---
name: photoshop-glass-product-retouch
title: "Glass cutouts with Multiply, Screen and opaque detail masks"
description: "Separate absorption, specular reflections and opaque details to preserve transparency on a new background."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [glass, e-commerce, Multiply, Screen, product retouching]
sources:
  - title: "Blending mode descriptions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "Mask layers with vector masks in Adobe Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/mask-layers-with-vector-masks.html"
  - title: "产品修图，给白葡萄酒进行精修 - 淘宝美工 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149622.html"
  - title: "产品修图，通过PS给透明手机壳精修 - 淘宝美工 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2021/149618.html"
---

# Glass cutouts with Multiply, Screen and opaque detail masks

For transparent objects photographed on white, the outer contour limits coverage while separate blend modes reconstruct the internal tones.

1. Trace the outer edge with **Pen (P)** in **Path** mode. Apply `Layer > Vector Mask > Current Path`. Place the replacement background underneath.
2. Duplicate twice with **Cmd+J** (Windows **Ctrl+J**) and hide the upper copies. Set the bottom cutout to **Multiply**. Clip **Levels** to it with **Option+Cmd+G** (Windows **Alt+Ctrl+G**). Set the white input to the sampled backdrop value so it becomes neutral white.
3. Set the middle copy to **Screen**. **Option-click** (Windows **Alt-click**) **Add Layer Mask** to create a black mask. Reveal only specular reflections with white.

![Optical components · Absorption, Reflections, Opaque details](./assets/diagram.svg)

4. Show the upper copy in **Normal** mode. Select the opaque details and add a pixel mask. These areas now block the replacement background completely.
5. Reduce **Screen** opacity if bright edges look chalky. For strong refraction, mask a warped copy of the new background beneath the glass layers.

![Layers · Opaque details, Reflections, Transmission](./assets/settings.svg)
