---
name: blender-compositor-color-balance
title: "Color Balance tonal wheels, ASC-CDL and white point"
description: "Choose a correction model and limit its influence with a grayscale factor."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Color Balance", "Lift Gamma Gain", "ASC-CDL", "White Point"]
sources:
  - title: "Blender 4.5 · Color Balance Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/color/adjust/color_balance.html"
  - title: "Blender 5.0 · Color Balance Node"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/color/adjust/color_balance.html"
  - title: "Blender 4.5 · Color Management"
    url: "https://docs.blender.org/manual/en/4.5/render/color_management.html"
---

# Color Balance tonal wheels, ASC-CDL and white point

Color Balance changes image values upstream of the display transform. Keep the view transform fixed when comparing corrections.

- In the Compositor press **Shift+A** and search **Color Balance**. Connect **Render Layers → Image** to the color input and route the output to **Viewer**.

- **Lift** chiefly shifts shadows, **Gamma** adjusts midtones and **Gain** changes highlights. Their ranges overlap. Drag a wheel toward a hue to add it or toward its complement to counter a cast.

- For **Offset/Power/Slope (ASC-CDL)** start at Offset 0, Power 1 and Slope 1. With zero basis and positive values, the per-channel order is `(input × slope + offset)^power`.

![Approximate tonal influence](./assets/controls.svg)

- For **White Point** set input temperature and tint to the source illuminant and output to the intended white. Matching both pairs produces a neutral adaptation.

- Feed a matte to the factor. Black preserves the input, white applies the correction. Connect the result to **Composite** in 4.5 or **Group Output** in 5.0.
