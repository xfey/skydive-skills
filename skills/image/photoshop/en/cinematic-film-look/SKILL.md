---
name: photoshop-cinematic-film-look
title: "Film curve, red halation and fine grain"
description: "Lift the black point, roll off whites and build a red fringe from a blurred copy of the brightest pixels."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [film look, halation, Curves, grain, Screen]
sources:
  - title: "Adjust color and tone with Curves adjustment"
    url: "https://helpx.adobe.com/photoshop/using/curves-adjustment.html"
  - title: "Use advanced blending options in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "3 ways to Crush/Lift the Blacks in Photoshop (Easy film look) - Shutter...Evolve"
    url: "https://www.shutterevolve.com/3-ways-crushlift-blacks-photoshop-easy-film-look/"
  - title: "Film Effects in Photoshop and Lightroom: 10 Epic Looks"
    url: "https://phlearn.com/tutorial/advanced-cinematic-and-film-effects-in-photoshop/"
  - title: "Dehancer | Halation"
    url: "https://www.dehancer.com/learn/article/halation"
---

# Film curve, red halation and fine grain

Use a night scene with small lamps against dark shapes. Extract the lights before flattening the contrast so only bright edges glow.

1. Select the top visible layer. Stamp visible layers with **Shift+Option+Cmd+E** (Windows **Shift+Alt+Ctrl+E**). Name the new pixel layer **Halation**.
2. On this copy use **Cmd+L** (Windows **Ctrl+L**) for `Image > Adjustments > Levels`. Set RGB **Input Levels** to **210 / 1.00 / 250**. Raise 210 until only light sources remain against black.
3. Apply `Filter > Blur > Gaussian Blur`, **8–20 px** for a 4000 px long edge. Set **Screen**, **25–45% Opacity**. In `Layer > Layer Style > Blending Options > Advanced Blending`, leave **R** checked and clear **G** and **B**. Black contributes nothing in Screen and only red spills beyond the lamp.

![Screen layer with only the red channel active below the film curve and grain](./assets/stack.svg)

4. Above it add `Layer > New Adjustment Layer > Curves`. In **Properties**, set RGB **Input → Output** points **0→16, 55→50, 128→130, 205→216, 255→242**. Move the two existing endpoints.
5. Create a top pixel layer with **Shift+Cmd+N** (Windows **Shift+Ctrl+N**). Choose `Edit > Fill` and set **Contents** to **50% Gray**, then `Filter > Noise > Add Noise` at **5–8%**, **Gaussian**, **Monochromatic**. Set **Soft Light** at **30–50%**.

![RGB points lift the toe and compress the brightest whites](./assets/curve.svg)

![Illustrated night lights with raised blacks, red edge bloom and grain](./assets/before-after.png)
