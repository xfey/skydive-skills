---
name: cinema-4d-instance-modes
title: "Instance, Render Instance and Multi-Instance"
description: "Choose how much geometry and object bookkeeping repeated copies share."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Instance", "Render Instance", "Multi-Instance"]
sources:
  - title: "Cinema 4D 2026 · Instance Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OINSTANCE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
---

# Instance, Render Instance and Multi-Instance

Choose how much geometry and object bookkeeping repeated copies share.

- In **Instance → Object** drag a source into **Reference Object**. For a Cloner choose **Object → Instance Mode**. Changing the source updates all linked copies.

- Use **Instance** for separately deformed copies. It permits individual modifications but can require evaluated geometry for each copy.

![Instance (Local deformation) · Render Instance (Shared mesh) · Multi-Instance (Batched transforms)](./assets/controls.svg)

- **Render Instance** shares the source geometry at render time. Position, scale and rotation may vary. Deform the source for a shared change since copies cannot take individual mesh deformations.

- **Multi-Instance** batches transforms by source. In an Instance object supply a Positions Source such as Matrix. In a Cloner lower Viewport Mode detail for dense arrays. Switch back for unsupported per-copy dynamics.
