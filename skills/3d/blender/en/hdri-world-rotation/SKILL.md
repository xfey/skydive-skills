---
name: blender-hdri-world-rotation
title: "World HDRI mapping, Z rotation and background strength"
description: "Aim a panoramic light source with a Mapping node and tune illumination independently of its angle."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["HDRI", "World", "Environment Texture", "Mapping", "reflections"]
sources:
  - title: "Blender 4.5 · World Environment"
    url: "https://docs.blender.org/manual/en/4.5/render/lights/world.html"
  - title: "Blender 4.5 · Environment Texture Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/textures/environment.html"
  - title: "Blender 4.5 · Mapping Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/vector/mapping.html"
---

# World HDRI mapping, Z rotation and background strength

Rotate the lookup vector to change the direction of illumination. Background strength scales radiance across the panorama.

- Switch the Shader Editor from **Object** to **World**. Create a world if needed. Keep **Background → World Output · Surface** connected.

- Add **Environment Texture** with **Shift+A**, load a latitude–longitude HDR or EXR, choose **Equirectangular**, and connect Color to **Background · Color**.

- Wire **Texture Coordinate · Generated → Mapping · Vector → Environment Texture · Vector**. Set Mapping type to **Point**, scale **1** on all axes.

![World sockets · Vector · Background · World · Surface](./assets/setup-net.svg)

- In Rendered view use the scene world. For Material Preview enable **Scene World** in the shading popover so the preview studio stops overriding it.

- Sweep **Mapping → Rotation Z** through **0°, 45°, 90°**. The coordinates rotate, so a bright landmark moves in the opposite direction. Leave X and Y at zero for a level horizon.

- Tune **Background → Strength** from **1** to **0.5** to halve environment lighting. To animate a sweep, hover Z and press **I** at the start and end values.

![Reflection sweep · Z = 0° · Z = 90°](./assets/result-hdri.svg)
