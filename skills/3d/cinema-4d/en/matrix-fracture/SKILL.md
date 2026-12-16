---
name: cinema-4d-matrix-fracture
title: "Matrix positions, Fracture and Voronoi sources"
description: "Separate placement, control of existing parts and generation of new fragments."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Matrix", "Fracture", "Voronoi Fracture"]
sources:
  - title: "Cinema 4D 2026 · Matrix Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_MATRIX-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Fracture Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_FRACTURE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Voronoi Fracture · Sources"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_FRACTUREVORONOI-ID_SOURCES.html"
---

# Matrix positions, Fracture and Voronoi sources

Separate placement, control of existing parts and generation of new fragments.

- Use **MoGraph → Matrix → Generate → Matrices Only** for transforms without renderable clones. Add effectors here. Several Object-mode Cloners can reference the same Matrix.

- For distinct existing objects place them under **Fracture**. **Straight** treats each direct child as a clone. **Explode Segments** separates disconnected mesh islands for independent transforms.

![Matrix (Transforms) · Fracture (Existing parts) · Voronoi Fracture (Seed points)](./assets/controls.svg)

- To cut a solid, wrap it in **Voronoi Fracture**. In **Sources** adjust the point generator count and seed or drag in a Matrix. Each site defines a nearest-point cell clipped by the mesh.

- Disable the default point source when replacing it. Cluster points for smaller fragments locally. Use a Plain Effector on the fracture object to separate pieces without changing the cut pattern.
