---
name: cinema-4d-uv-seams-relax
title: "UV seams, unwrap and constrained relaxation"
description: "Choose cuts on the mesh, unfold islands and relax distortion while preserving pinned boundaries."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Mark as Seam", "UV Unwrap", "Relax UV"]
sources:
  - title: "Cinema 4D 2026 · Mark as seam"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Tools_Mark_As_Seam.html"
  - title: "Cinema 4D 2026 · UV Unwrap and Relax"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVUNWRAP.html"
  - title: "Cinema 4D 2026 · UV Unwrap and Relax · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVUNWRAP-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · UV Tools and Commands"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Tools_in_Mesh_Menu.html"
---

# UV seams, unwrap and constrained relaxation

Choose cuts on the mesh, unfold islands and relax distortion while preserving pinned boundaries.

- In **UV Edit** select mesh edges along the intended cuts. In 2026 use **⇧C → Mark as seam**. In older Relax UV controls use the selected edges as cuts. A closed surface needs an opening to unfold.

- Select the polygon region. In **UV Unwrap and Relax** use Reset & Unwrap for a fresh layout. For local corrections keep the existing UVs and relax the selection.

![Mark as Seam (Edge selection) → UV Unwrap (Separate islands) → Relax UV (ABF · LSCM)](./assets/controls.svg)

- **LSCM** is a fast conformal solve. **ABF** optimizes angles and can reduce distortion on curved islands at higher cost. Compare checker aspect at equal island scale.

- Use **Pin Boundaries** to hold the outline or **Pin to Neighbors** to retain contact with adjacent UVs. Disable Pack Islands while iterating if the existing placement must stay intact.
