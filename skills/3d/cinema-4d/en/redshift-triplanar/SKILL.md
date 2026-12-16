---
name: cinema-4d-redshift-triplanar
title: "Tri Planar axes, blending and reference space"
description: "Project textures without UV seams and choose whether the projection follows motion and deformation."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Tri Planar", "Redshift", "World", "Object", "Reference"]
sources:
  - title: "Redshift · Tri Planar"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Tri+Planar.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
  - title: "Redshift · Maxon Noise"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Maxon+Noise.html"
---

# Tri Planar axes, blending and reference space

Project textures without UV seams and choose whether the projection follows motion and deformation.

- In **Node Editor** press **C → Tri Planar**. Wire a Texture node into Image X with **Same Image On Each Axis** enabled. For directional textures disable it and supply X, Y and Z separately.

- Use **Blend Amount** for transition width and Blend Curve for its profile. Very narrow blends reveal axis changes. Wide blends can double fine patterns where projections meet.

![World (Fixed in scene) · Object (Follows transform) · Reference (Follows deformation)](./assets/controls.svg)

- Scale counts tiles per unit. In World space with meters selected, Scale 2 repeats twice per meter. World projection remains stationary as objects pass through it.

- Choose Object space to follow rigid transforms and instances. Choose Reference for deforming geometry with reference-pose coordinates. Feed the projected output into Base Color or a scalar mask.
