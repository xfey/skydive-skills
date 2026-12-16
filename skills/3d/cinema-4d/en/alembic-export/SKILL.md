---
name: cinema-4d-alembic-export
title: "Alembic baking, coordinate space and cache exchange"
description: "Bake evaluated animation to .abc with an explicit frame range, unit scale and transform space."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Source", "Frame range", "Alembic"]
sources:
  - title: "Cinema 4D 2026 · Bake as Alembic / and Delete"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58201.html"
  - title: "Cinema 4D 2026 · Alembic Export Settings · Alembic Export Settings"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FALEMBICEXPORT-ABCEXPORT_GROUP.html"
  - title: "Cinema 4D 2026 · Alembic"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/50804.html"
  - title: "Cinema 4D 2026 · Cloth tag · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CLOTHTAG-SIMULATION_CACHE_GROUP.html"
---

# Alembic baking, coordinate space and cache exchange

Bake evaluated animation to .abc with an explicit frame range, unit scale and transform space.

- Use **⇧C → Bake as Alembic** for a selected animation branch or **File → Export → Alembic** for exchange. The resulting cache stores evaluated samples. Keep the source rig for later parameter changes.

- Set the frame interval and enable Selection Only for a subset. With simulations, cache interacting objects first so export reads the intended state even when the export range begins later.

![Source (Evaluated geometry) → Frame range (Start → End) → Alembic (.abc)](./assets/controls.svg)

- Enable **Global Coordinates** for selected objects whose parent is omitted. Retain local coordinates when exporting the intact hierarchy. Match Scale and destination units to prevent a second conversion.

- Choose between a subdivision cage with weights and a resolved surface as supported downstream. Enable Cameras or Splines only when needed. Compare first and last frames at the same fps on import.
