---
name: rhino-offset-shell
title: "OffsetSrf walls, Shell openings and planar caps"
description: "Build thickness from an open skin or hollow a closed polysurface by removing faces."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["OffsetSrf", "Shell", "Cap", "BothSides", "Solid"]
sources:
  - title: "McNeel · Rhino 8 · OffsetSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/offsetsrf.htm"
  - title: "McNeel · Rhino 8 · Cap"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/cap.htm"
---

# OffsetSrf walls, Shell openings and planar caps

**Surface → Offset Surface** (`_OffsetSrf`) measures a distance along local normals. Click direction arrows or use **FlipAll** to change sides.

- **BothSides** offsets by distance d on each side, giving 2d between parallel results. **Solid** connects corresponding open boundaries with side walls.

- For a single face **Loose** keeps the original control structure, allowing distance variation. A tight concave radius smaller than d can cause self-intersection.

![OffsetSrf walls, Shell openings and planar caps · BothSides / Solid / Shell](./assets/controls.svg)

- Use **Solid → Shell** (`_Shell`) on a simple closed manifold polysurface. Select faces to remove and enter **Thickness**. With saved History use **EditThickness** for later changes.

- For an existing planar opening use **Cap Planar Holes** (`_Cap`). The new face spans a closed coplanar boundary. A warped opening needs a fitted surface.
