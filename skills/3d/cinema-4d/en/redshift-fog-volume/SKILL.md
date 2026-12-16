---
name: cinema-4d-redshift-fog-volume
title: "Environment fog, light scattering and VDB channels"
description: "Use global distance attenuation for haze or shade a bounded density grid with Standard Volume."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Environment Fog", "Scattering", "Standard Volume"]
sources:
  - title: "Redshift · Volumetric Scattering And Fog"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Volumetric+Scattering+And+Fog.html"
  - title: "Redshift · Volume Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Volume+Object.html"
  - title: "Redshift · Material Standard Volume"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Material+Standard+Volume.html"
---

# Environment fog, light scattering and VDB channels

Use global distance attenuation for haze or shade a bounded density grid with Standard Volume.

- Use **⇧C → Redshift Environment** and enable volume scattering. Reduce **Viewing Distance (m)** to increase attenuation. At that distance about 90% of light has been absorbed.

- Set a light’s volume contribution above zero for visible beams. Adjust Anisotropy around 0 for the balance of forward and backward scattering. Height and Ground Point confine low fog.

![Environment Fog (Viewing Distance) · Scattering (Anisotropy) · Standard Volume (density)](./assets/controls.svg)

- For local volumes create a **Redshift Volume** and select the .vdb path or sequence. Inspect available grids and their exact case. Set the sequence timing relative to the cached frames.

- Connect **Standard Volume** to the material Output’s Volume port. Enter the density grid name in Channel. For thermal emission use the temperature grid and tune emission independently of scattering.
