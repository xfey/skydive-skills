---
name: cinema-4d-redshift-displacement
title: "Redshift displacement range and subdivision"
description: "Convert a height map into signed geometry offsets with enough render-time resolution."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Texture", "Displacement", "RS Object"]
sources:
  - title: "Redshift · Displacement"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Displacement.html"
  - title: "Redshift · Tessellation And Displacement"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Tessellation+And+Displacement.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
---

# Redshift displacement range and subdivision

Convert a height map into signed geometry offsets with enough render-time resolution.

- In the Redshift Node Editor load a scalar **Texture** as Raw and connect it to **Displacement → TexMap**. Route displacement to **Output → Displacement** and the material separately to Surface.

- For a neutral midpoint use **Change Range** from 0…1 to −1…1. At Scale 2 the endpoints are −2 and +2 before object multipliers. Keep 0…1 when black should remain stationary.

![Texture (Raw · 0 … 1) → Displacement (−1 … +1) → RS Object (Subdivision)](./assets/controls.svg)

- In the **Redshift Object** tag override subdivision and displacement for this mesh. With vertex displacement increase subdivision until the mesh resolves the shortest important features.

- A manual displacement maximum must cover the largest absolute offset after scaling. Too small a bound clips geometry. For vector maps match the encoded space and tangent UV set instead of remapping RGB as height.
