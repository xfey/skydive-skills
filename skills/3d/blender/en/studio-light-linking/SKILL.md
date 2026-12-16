---
name: blender-studio-light-linking
title: "Area light size, receiver lists and shadow linking"
description: "Control penumbra size and restrict direct lighting and shadow casting independently."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Area light size, receiver lists and shadow linking

Apparent source size controls shadow softness. Linking changes which objects participate in direct lighting.

- In Object Mode use **Shift+A → Light → Area**. In light data increase **Size** for a broader reflection and softer penumbra at fixed distance.

- **Shift+D** duplicates a light with independent settings. With equal size and distance a **100 W** key and **25 W** fill give a 4:1 power ratio. Incidence angle also affects illumination.

- Choose **Rectangle** to control two dimensions separately. Rotate the long axis to orient elongated highlights.

![Top view · Key · 100 W · Fill · 25 W · Rim · 60 W · Camera](./assets/setup-studio.svg)

- In Cycles select receivers first and Shift-select the emitter last. Use **Ctrl+L → Link Receivers to Emitter → Include** or **F3** to find the operator.

- In **Object Properties → Shading → Light Linking** drag additional receivers from the Outliner. An include-only list limits direct illumination to its members.

- An exclusion-only list lights everything else. Use **Shadow Linking** to control blockers independently. Indirect bounce can still reach unlinked surfaces.

![Direct receivers · All receivers · Included · No direct rim](./assets/result-net.svg)
