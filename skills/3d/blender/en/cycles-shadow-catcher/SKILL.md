---
name: blender-cycles-shadow-catcher
title: "Cycles Shadow Catcher pass and alpha compositing"
description: "Keep contact shadows on an invisible receiver and combine the separate pass with a background image."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cycles", "Shadow Catcher", "Alpha Over", "Multiply"]
sources:
  - title: "Blender 4.5 · Object"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/object_settings/object_data.html"
  - title: "Blender 4.5 · Passes"
    url: "https://docs.blender.org/manual/en/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · Alpha Over Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/color/mix/alpha_over.html"
---

# Cycles Shadow Catcher pass and alpha compositing

A catcher retains lighting interactions on an otherwise invisible receiver. Its separate pass captures additional indirect contributions.

- Choose **Cycles** and enable **Render Properties → Film → Transparent**. Align the receiver with the intended contact plane and orient its normals toward the lit side.

- On the receiver enable **Object Properties → Visibility → Mask → Shadow Catcher**. Leave shadow casters visible to shadow rays.

- For separate control enable **View Layer Properties → Passes → Light → Other → Shadow Catcher** and render with **F12**. With this pass disabled Blender uses a simpler approximation, also used in the viewport.

![Scene-linear composite order](./assets/controls.svg)

- In the Compositor use **Shift+A → Mix Color → Multiply** at factor 1. Multiply the linear background by **Render Layers → Shadow Catcher**. White is neutral and darker values reduce light.

- Use the multiplied image as the **Alpha Over** background and the rendered image as foreground. Lower the Multiply factor for weaker shadows. Keep the catcher pass free of display transforms.
