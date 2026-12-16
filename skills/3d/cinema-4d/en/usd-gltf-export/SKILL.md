---
name: cinema-4d-usd-gltf-export
title: "USD layers, USDZ packaging and glTF animation"
description: "Select exchange settings for scene structure, baked textures or compact animated delivery."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["glTF", "USD", "USDZ", "GLB"]
sources:
  - title: "Cinema 4D 2026 · USD Export Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER.html"
  - title: "Cinema 4D 2026 · USD Export Options · Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER-USDEXPORTER_GROUP_SETTINGS.html"
  - title: "Cinema 4D 2026 · USD Export Options · Materials"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FUSDEXPORTER-USDEXPORTER_GROUP_MATERIALS.html"
  - title: "Cinema 4D 2026 · glTF Export Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGLTFEXPORTER.html"
  - title: "Cinema 4D 2026 · glTF Export Settings · Animation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGLTFEXPORTER-GLTFEXPORTER_GROUP_ANIMATIONS.html"
---

# USD layers, USDZ packaging and glTF animation

Select exchange settings for scene structure, baked textures or compact animated delivery.

- In **File → Export → USD** choose a layer file or **Zipped (.usdz)** for a packaged archive. Enable Instances for repeated sources, then choose the cameras, geometry, UVs and normals to include.

- Use **Bake Materials** for procedural surfaces that need raster textures. Set Width and Height relative to UV coverage. For character exchange enable Skin and bake procedural joint motion to keys first.

![USD (Layer + Instances) · USDZ (Zipped) · GLB (Animation)](./assets/controls.svg)

- In **File → Export → glTF** choose .gltf or binary .glb. Use Base Color, Metalness and Roughness inputs and bake renderer-specific nodes. Opacity takes precedence over Transmission in supported conversions.

- Under **Animation** select Transform, Morph or Skin as needed. Use Bake Animation for evaluated transforms. The exporter keeps four joint weights per point. Normalize them and assign otherwise unweighted points to a root joint. Arbitrary PLA needs a geometry-cache route.
