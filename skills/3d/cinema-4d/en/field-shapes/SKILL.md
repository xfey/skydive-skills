---
name: cinema-4d-field-shapes
title: "Linear and shaped field falloffs"
description: "Choose a field by the spatial distance that should determine each sample’s strength."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fields", "Linear Field", "Spherical Field", "Torus Field"]
sources:
  - title: "Cinema 4D 2026 · Linear Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLINEAR-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spherical Field · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FSPHERE-ID_FIELDPROPERTIES.html"
  - title: "Cinema 4D 2026 · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58091.html"
  - title: "Cinema 4D 2026 · Cone Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FCONE.html"
---

# Linear and shaped field falloffs

Choose a field by the spatial distance that should determine each sample’s strength.

- Open **Plain → Fields** and create a Linear Field. Set Direction to the travel axis. With linear remapping, doubling Length halves the rate of change per unit inside the ramp.

- Move the Field object in Object Manager to sweep through stationary clones. **Clip to Shape** changes how samples outside its extent combine with lower layers.

![Linear Field (Length + Direction) · Spherical Field (Center → Radius) · Torus Field (Ring + Tube)](./assets/controls.svg)

- Choose **Spherical** for equal distance from a center or **Box** for independent dimensions. **Cylinder** gives flat ends, **Capsule** rounds the ends and **Cone** changes radius along its axis.

- A **Torus Field** isolates a ring without filling its center. Adjust the ring radius separately from its tube. Use the Remapping curve to sharpen the transition without resizing the volume.
