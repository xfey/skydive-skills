---
name: cinema-4d-redshift-standard
title: "Redshift Standard Material layers and energy balance"
description: "Separate the base surface, transmissive volume and outer coat when building a physically based material."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Standard Material", "Metalness", "Transmission", "Redshift", "Reflection", "Coat", "Thin Film"]
sources:
  - title: "Redshift · Standard Material"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Standard_Material.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
---

# Redshift Standard Material layers and energy balance

Separate the base surface, transmissive volume and outer coat when building a physically based material.

- Choose **⇧C → Standard Material** in a Redshift project. Open the Node Editor and connect Standard Material to **Output → Surface**. Feed a color texture to Base Color and scalar maps as Raw data.

- Use **Metalness** 0 for a dielectric or 1 for a conductor whose reflection is tinted by Base Color. Reflection Roughness near 0 yields sharp reflections. Higher values broaden the highlight.

![Reflection (Roughness 0 → 1) · Coat (Separate roughness) · Thin Film (Thickness in nm)](./assets/controls.svg)

- Raise **Transmission** for refractive light through a solid and set Depth in scene scale for absorption. **Thin Walled** suits a single sheet. For diffuse scattering inside a solid use Subsurface Weight and Radius.

- **Coat** adds a separate reflective interface with its own IOR and Roughness. **Thin Film** changes interference color with thickness in nanometers and viewing angle. Neither requires changing base metalness.
