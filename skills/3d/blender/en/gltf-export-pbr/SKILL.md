---
name: blender-gltf-export-pbr
title: "glTF axis conversion, PBR textures and morph export"
description: "Choose GLB or separate files, preserve metallic-roughness channels and export compatible animation data."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["glTF 2.0", "GLB", "Shape Keys", "PBR", "+Y Up"]
sources:
  - title: "Blender 4.5 · glTF 2.0"
    url: "https://docs.blender.org/manual/en/4.5/addons/import_export/scene_gltf2.html"
  - title: "Blender 5.0 · glTF 2.0"
    url: "https://docs.blender.org/manual/en/5.0/addons/import_export/scene_gltf2.html"
---

# glTF axis conversion, PBR textures and morph export

glTF uses meters and a right-handed Y-up coordinate system. Blender converts its Z-up scene on export and reverses this on import.

- Use **File → Export → glTF 2.0** or **F3 → Export glTF 2.0**. Choose **.glb** for a binary bundle or **.gltf** with separate binary and texture files for external editing.

- Leave **Transform → +Y Up** enabled for standard glTF. At meter scale a 1 m span should export as one unit. Avoid adding a second manual 90° rotation.

- Connect images to **Principled BSDF**. Feed a Non-Color packed texture through **Separate Color**, green to Roughness and blue to Metallic. Bake unsupported procedural networks to images.

![Axis and unit conventions](./assets/controls.svg)

- For morph targets enable **Data → Shape Keys** and keep **Apply Modifiers** off to preserve vertex correspondence. For **Animation → Mode**, choose **Actions** for associated actions or **NLA Tracks** for track-based clips.

- Use **File → Import → glTF 2.0** for either container. Keep external resources relative to the .gltf file. UV seams and split normals can increase exported vertex counts.
