---
name: blender-principled-pbr-maps
title: "Principled BSDF color spaces, ORM channels and tangent normals"
description: "Route color, packed ORM channels and tangent normals through the correct color spaces into Principled BSDF."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Principled BSDF color spaces, ORM channels and tangent normals

Base color uses its image color space. Packed scalar channels and encoded normals need uncorrected numeric values.

- In the Shader Editor keep **Principled BSDF → Material Output · Surface**. Use **Shift+A** to search for **Image Texture**. Use **Shift+D** for independent nodes for albedo, packed ORM and normal data.

- Feed **Texture Coordinate · UV** to all three Vector inputs. Leave albedo at **sRGB** and connect **Color → Base Color**.

- Set ORM to **Non-Color**. Feed **Separate Color** in **RGB** mode. Connect **Green → Roughness** and **Blue → Metallic**. Reserve red for AO export.

![Packed channels · Export · BSDF · Roughness · BSDF · Metallic](./assets/setup-net.svg)

- Set the normal image to **Non-Color**. Connect its color to `Normal Map → Color`, keep **Tangent** space and use the same UV map the baker used.

- Connect **Normal → Principled BSDF · Normal**. Start at **Strength 1**. If pits look raised with a DirectX map, invert only green with **1 − G** before recombining RGB.

- If the supplier gives gloss instead of roughness, insert **Math → Subtract** with **1** in the first input and gloss in the second.

![Color and data paths · Base Color · Normal Map · Roughness](./assets/result-net.svg)
