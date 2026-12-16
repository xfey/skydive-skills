---
name: blender-studio-light-linking
title: "Three-point studio lighting with a linked rim"
description: "Balance three area lights around a product and restrict the rim to the subject without lighting the backdrop."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["three-point lighting", "Area", "Light Linking", "rim light"]
sources:
  - title: "Blender 4.5 · Light Objects"
    url: "https://docs.blender.org/manual/en/4.5/render/lights/light_object.html"
  - title: "Blender 4.5 · Light Linking"
    url: "https://docs.blender.org/manual/en/4.5/render/lights/light_linking.html"
  - title: "Blender Guru · Blender 4.0 Donut Tutorial — Lighting"
    url: "https://www.blenderguru.com/posts/blender-4-beginner-donut-tutorial"
---

# Three-point studio lighting with a linked rim

For a 40 cm product place the camera at six o’clock. The powers below assume lights roughly 1 m away and a dim World.

1. Use **Shift+A → Light → Area** at eight o’clock. Aim it down about **35°** at the subject. Start with **Size 0.8 m**, **Power 100 W** and inspect the reflection in Rendered view.
2. Duplicate with **Shift+D** to four o’clock for fill. Aim again and set **25 W**. Raise power only until the dark side shows texture.
3. Place a third Area at one o’clock behind the object, **60 W**. Choose **Rectangle**, about **0.15 × 0.7 m**, and rotate the long reflection onto the silhouette.

![Top view · Key · 100 W · Fill · 25 W · Rim · 60 W · Camera](./assets/setup-studio.svg)

4. Select the product parts first, then Shift-select the rim light last. Press **Ctrl+L → Link Receivers to Emitter → Include**. This creates an include list for that emitter.
5. Open the light’s `Object Properties → Shading → Light Linking`. Drag further parts from the Outliner. With only included objects, the backdrop receives no direct rim light.
6. For a set where everything except the floor should receive rim, use a list containing only the excluded floor. **Shadow Linking** separately controls blockers.

![Direct receivers · Set + product · Product · No direct rim](./assets/result-net.svg)
