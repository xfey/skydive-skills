---
name: cinema-4d-redshift-bump
title: "Bump height, normal maps and Round Corners"
description: "Perturb shading normals from scalar height, RGB vectors or proximity to sharp edges."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Bump Map", "Normal Map", "Round Corners"]
sources:
  - title: "Redshift · Bump Map"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bump+Map.html"
  - title: "Redshift · Normal Map"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Normal+Map.html"
  - title: "Redshift · Round Corners"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Round+Corners.html"
  - title: "Redshift · Bump Blender"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bump+Blender.html"
---

# Bump height, normal maps and Round Corners

Perturb shading normals from scalar height, RGB vectors or proximity to sharp edges.

- In **Node Editor → Texture** set data textures to Raw. Wire grayscale height to **Bump Map → Input**, select Height Field and feed the result to the Standard Material Bump Map port.

- For RGB normal textures use **Normal Map** or Bump Map with Tangent-Space Normal input. Redshift expects OpenGL normals. Switch **Flip Normal Y** for a DirectX green channel.

![Bump Map (Height · Raw) · Normal Map (Tangent space) · Round Corners (Radius)](./assets/controls.svg)

- Set **Round Corners → Radius** in scene units. Route it to the bump input or combine it with another bump signal through **Bump Blender**. Start below the smallest bevel width in the mesh.

- Height Scale controls shading relief. These nodes leave the silhouette unchanged. Use geometric bevels or displacement when the contour or cast shadow must follow the relief.
