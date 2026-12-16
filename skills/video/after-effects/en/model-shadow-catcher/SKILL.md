---
name: after-effects-model-shadow-catcher
title: "Advanced 3D environment lighting and shadow catchers"
description: "Use HDR illumination for imported models and composite only their shadows over a 2D layer."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["GLB", "HDRI", "Environment Light", "shadow catcher", "Advanced 3D"]
sources:
  - title: "Import and add 3D models to your composition"
    url: "https://helpx.adobe.com/after-effects/desktop/import-files/import-and-add-3d-models/import-3d-model.html"
  - title: "Create realistic reflections and ambient lighting in a 3D scene"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/create-realistic-reflections-and-ambient-lighting/image-based-lighting.html"
  - title: "Shadow catchers"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/cast-and-accept-shadows/shadow-catchers.html"
---

# Advanced 3D environment lighting and shadow catchers

A shadow catcher uses **Accepts Shadows > Only** to render the projected shadow while keeping the receiving surface transparent.

1. Import a `.glb`, an HDR panorama and a plate with **Cmd+I** (Windows **Ctrl+I**). Put the model above the 2D plate. Check **Composition Settings > 3D Renderer > Advanced 3D**.

2. Add the HDR layer. Choose `Layer > New > Light`, type **Environment**. In **Light Options > Source** pick the HDR layer. Leave the source image’s visibility off.

![Advanced 3D · HDR environment · Floor plane · Shadows only](./assets/diagram.svg)

3. Enable **Casts Shadows** on the environment light and model. Rotate the light around Y to match the brightest side of the plate.

4. Add a solid between model and plate. Enable 3D, rotate X **90°**, then scale it wide. In a side view move the plane until it touches the model’s base.

5. Press **AA** on the floor. Turn **Casts Shadows** off and set **Accepts Shadows > Only**. If the shadow ends abruptly, enlarge the floor to contain its full length.
