---
name: cinema-4d-cloner-object
title: "Object distribution, normals and clone density"
description: "Use the target’s topology for exact positions or sample its surface and interior independently."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cloner", "Vertex", "Edge", "Surface"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Matrix Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_MATRIX-ID_OBJECTPROPERTIES.html"
---

# Object distribution, normals and clone density

Use the target’s topology for exact positions or sample its surface and interior independently.

- In **MoGraph → Cloner → Object** choose Object mode. Keep the repeated mesh as a child. Drag a separate polygon target into the **Object** link.

- Choose **Vertex** for one clone per point, **Edge** for edge placement or **Polygon Center** for one per face. Retopology can change clone counts and numbering.

![Vertex (Point count) · Edge (Edge centers) · Surface (Count + Seed)](./assets/controls.svg)

- **Surface** uses Count and Seed. Keep Seed fixed when comparing densities. **Volume** fills the interior, so use a closed target. A compatible Selection tag confines placement to part of the target.

- Enable **Align Clone** to aim local Z along normals. Correct a sideways source in **Transform → Rotation**. For reusable positions, link a Matrix object as the target.
