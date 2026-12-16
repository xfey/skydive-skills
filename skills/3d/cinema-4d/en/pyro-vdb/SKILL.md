---
name: cinema-4d-pyro-vdb
title: "Pyro Output VDB sequences and Upres"
description: "Cache a reproducible base simulation and add higher-frequency detail to a separate sequence."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pyro", "Pyro Output", "Cache Paths", "Upres"]
sources:
  - title: "Cinema 4D 2026 · Pyro Output · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pyro Output · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-PYRO_OBJECT_CACHE_GROUP.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Pyro Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_PYROPROPERTIES.html"
---

# Pyro Output VDB sequences and Upres

Cache a reproducible base simulation and add higher-frequency detail to a separate sequence.

- Select **Pyro Output → Object**. Keep Density for opacity, Temperature for heat-based shading and Velocity for motion vectors or Upres. **On Export** writes a channel during caching.

- For Upres include **Velocity** and disable **Mask Velocity**. An incomplete velocity grid leaves the refinement process without transport information outside the smoke.

![Pyro Output (Unmasked velocity) → Cache Paths (.vdb) → Upres (Factor 2)](./assets/controls.svg)

- Under **Cache** choose Template Filename and run Cache for this output or Cache Scene for multiple outputs. Select the resulting OpenVDB sequence in Cache Paths and enable cached playback.

- Choose **Upres Active Cache**. Factor 2 halves the voxel edge length. Use Additional Octaves and Noise Strength for fine detail. Return to the base simulation to change overall motion.
