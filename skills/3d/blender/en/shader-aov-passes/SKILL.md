---
name: blender-shader-aov-passes
title: "Shader AOV names, data types and custom passes"
description: "Expose intermediate shader colors or scalar masks as named compositor inputs."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Shader AOV", "AOV Output", "Render Layers", "Passes"]
sources:
  - title: "Blender 4.5 · AOV Output Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/output/aov.html"
  - title: "Blender 4.5 · Passes"
    url: "https://docs.blender.org/manual/en/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · Render Layers Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/input/scene/render_layers.html"
---

# Shader AOV names, data types and custom passes

An AOV records a shader value at render time. It can expose a procedural mask that varies within one material.

- In **View Layer Properties → Passes → Shader AOV** press **+**. Choose a unique name such as `mask_a`. Avoid built-in pass names and duplicates.

- Choose **Value** for one scalar or **Color** for RGB data. A grayscale factor generally needs only one channel.

- In the Shader Editor use **Shift+A → AOV Output**. Enter the exact pass name and wire the source to the matching input. Keep the existing **Material Output** connected.

![One name across three editors](./assets/controls.svg)

- To combine coverage across materials use the same AOV name in each contributing shader. Pass definitions belong to the View Layer, so add them on each required layer.

- Render with **F12**. In the Compositor pick that layer on **Render Layers**, connect the named output to **Viewer** or a factor, and use **File Output** for a separate EXR.
