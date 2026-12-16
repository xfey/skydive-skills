---
name: blender-principled-pbr-maps
title: "Wire a metal–roughness PBR material"
description: "Route color, packed ORM channels and tangent normals through the correct color spaces into Principled BSDF."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Principled BSDF", "PBR", "ORM", "Normal Map", "sRGB"]
sources:
  - title: "Blender 4.5 · Principled BSDF"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · Normal Map Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/vector/normal_map.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# Wire a metal–roughness PBR material

This recipe assumes a UV set, an sRGB albedo, an OpenGL normal map and an ORM image packed as occlusion, roughness, metallic.

1. In the Shader Editor keep **Principled BSDF → Material Output · Surface**. Use **Shift+A** to search for **Image Texture**. Duplicate it twice with **Shift+D** and load the three files.
2. Feed **Texture Coordinate · UV** to all three Vector inputs. Leave albedo at **sRGB** and connect **Color → Base Color**.
3. Set ORM to **Non-Color**. Feed **Separate Color** in **RGB** mode. Connect **Green → Roughness** and **Blue → Metallic**. Reserve red for AO export.

![Packed channels · Export · BSDF · Roughness · BSDF · Metallic](./assets/setup-net.svg)

4. Set the normal image to **Non-Color**. Connect its color to `Normal Map → Color`, keep **Tangent** space and use the same UV map the baker used.
5. Connect **Normal → Principled BSDF · Normal**. Start at **Strength 1**. If pits look raised with a DirectX map, invert only green with **1 − G** before recombining RGB.
6. If the supplier gives gloss instead of roughness, insert **Math → Subtract** with **1** in the first input and gloss in the second.

![Color and data paths · Base Color · Normal Map · Roughness](./assets/result-net.svg)
