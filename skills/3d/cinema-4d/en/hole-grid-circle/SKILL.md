---
name: cinema-4d-hole-grid-circle
title: "Grid hole filling and Fit Circle"
description: "Use neighboring edge flow to patch a hole or regularize its outline before filling."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Close Polygon Hole", "Boundary", "Grid", "Fit Circle"]
sources:
  - title: "Cinema 4D 2026 · Close Polygon Hole · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCLOSEHOLE-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Fit Circle · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLFITCIRCLE-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
---

# Grid hole filling and Fit Circle

Use neighboring edge flow to patch a hole or regularize its outline before filling.

- Press **M~D** for Close Polygon Hole. Hover on an open border to preview its extent. Click the intended loop, since an outer perimeter can also qualify as a hole.

- **Basic** creates triangles, quads or an N-gon. **Grid** follows nearby curvature and favors quads. Even spacing and roughly rectangular corners give the grid a clearer direction.

![Boundary (M~D) · Grid (Quad patch) · Fit Circle (Equal Spacing)](./assets/controls.svg)

- For a round opening select its border and use **⇧C → Fit Circle** before closing. Equal Spacing redistributes the points around the circumference.

- Enable **Project To Surface** to follow an existing curved mesh. Disable it for a coplanar loop. **Adjust Inner Points** redistributes interior points when fitting a polygon patch.
