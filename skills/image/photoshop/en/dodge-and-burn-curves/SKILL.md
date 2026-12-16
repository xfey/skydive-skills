---
name: photoshop-dodge-and-burn-curves
title: "Dodge and burn with two Curves and a check layer"
description: "Even small skin transitions with opposing Curves, inverted masks and a temporary monochrome contrast check."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [dodge and burn, Curves, masks, skin, retouching]
sources:
  - title: "Adjust color and tone with Curves adjustment"
    url: "https://helpx.adobe.com/photoshop/using/curves-adjustment.html"
  - title: "Retouching Skin with Dodging and Burning - Retouching Academy"
    url: "https://retouchingacademy.com/retouching-skin-with-dodging-and-burning/"
  - title: "人物磨皮，用高低频给人物进行磨皮 - 磨皮教程 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2023/150420.html"
---

# Dodge and burn with two Curves and a check layer

Treat a dark dent and its bright rim separately. Keep the broader shadow that gives the cheek its shape.

1. Add two `Layer > New Adjustment Layer > Curves` layers. In **Properties** set one RGB **Input → Output** point on each. Name **Dodge 128→166** and **Burn 128→94**. Set both to **Luminosity** to limit color shifts.
2. Click each white mask in turn and press **Cmd+I** (Windows **Ctrl+I**) to turn it black.

![Opposing RGB curves with unchanged black and white points](./assets/curve.svg)

3. Above both add `Layer > New Adjustment Layer > Black & White`. Add another Curves layer above that with **64→48** and **192→208**. Group just these top two with **Cmd+G** (Windows **Ctrl+G**) as **Check**. Leave the group in **Pass Through**.
4. At 100% zoom select **Brush (B)**, **Normal**, white, **Hardness 0%**, **Opacity 100%**, **Flow 1–3%**. Size it to the uneven patch. Paint short strokes on the Dodge mask over dark spots and on Burn over bright rims. With white and black as the foreground and background, press **X** to switch to black and ease back a stroke.
5. Hide Check to judge the color image. For larger cheek or forehead transitions, zoom out and enlarge the brush. Leave Check hidden for output.

![Temporary contrast and monochrome layers above the two black masks](./assets/stack.svg)

![Local dodge and burn evens patches while retaining directional light](./assets/before-after.png)
