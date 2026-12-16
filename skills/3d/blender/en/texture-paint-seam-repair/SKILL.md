---
name: blender-texture-paint-seam-repair
title: "Texture Paint image slots, seam bleed and projection culling"
description: "Target one canvas and UV layer, extend paint past island borders and protect hidden surfaces."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Texture Paint", "UV", "bleed", "occlusion", "paint slots"]
sources:
  - title: "Blender 4.5 · Texture Slots"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/texture_paint/tool_settings/texture_slots.html"
  - title: "Blender 4.5 · Options"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/texture_paint/tool_settings/options.html"
---

# Texture Paint image slots, seam bleed and projection culling

A seam on a thin shell needs padding in the image and projection limits in 3D. These solve different artifacts.

- In the Shader Editor locate the **Image Texture** feeding Base Color. Note its image name and UV map. Check that opposite sides occupy separate islands.

- Enter **Texture Paint**. In `Tool Settings → Texture Slots` choose **Single Image**, that image and its **UV Map**. Display the same file in the Image Editor.

- In **Options** start with **Bleed 4 px** for islands separated by at least **12 px**. Keep twice the bleed below the gap to avoid painting into a neighbor.

![Island edges · No padding · 4 px on each side](./assets/setup-bleed.svg)

- Enable **Occlude** and **Backface Culling**. Face the seam directly. Paint a short stroke across it in the 3D Viewport so Blender writes to both islands.

- Rotate to expose grazing faces for a second pass. If the far wall still changes, inspect overlapping UVs before increasing bleed.

- Use `Image → Save As` for a new generated image. For subsequent edits use **Save All Images** in Texture Slots to write external textures or update packed ones.

![Paint projection · Through both walls · Front surface only](./assets/result-project.svg)
