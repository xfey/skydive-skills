---
name: cinema-4d-liquid-mesh
title: "Liquid emission and mesh reconstruction"
description: "Choose an initial fill or a continuous stream, then reconstruct a surface independently of particle resolution in 2025.3+."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2025.3–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Liquid Fill", "Liquid Mesh", "Surface"]
sources:
  - title: "Cinema 4D 2026 · Introduction to Liquid Simulation"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Liquid_Particles_Introduction.html"
  - title: "Cinema 4D 2026 · Liquid Fill Emitter · Emission"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPLIQUIDFILLEMITTER-FP_LIQUIDFILLEMITTER_MESH.html"
  - title: "Cinema 4D 2026 · Liquid Mesh · Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLIQUIDMESH-LIQUID_MESH_PROPERTY.html"
  - title: "Cinema 4D 2026 · Liquid Mesh · Export"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OLIQUIDMESH-LIQUID_MESH_EXPORT_PANEL.html"
---

# Liquid emission and mesh reconstruction

Choose an initial fill or a continuous stream, then reconstruct a surface independently of particle resolution in 2025.3+.

- Use **⇧C → Liquid Fill Emitter** with a closed source for an initial volume. Set Fill Direction and Fill Percentage. Choose **Liquid Flow Emitter** for sustained inflow.

- Adjust particle spacing in simulation settings before meshing. Halving spacing can produce about eight times as many particles in a filled 3D region.

![Liquid Fill (Particle spacing) → Liquid Mesh (Voxel Size) → Surface (Smoothing iterations)](./assets/controls.svg)

- Add **Liquid Mesh** in the same Simulation Scene. Use Particle Groups Include or Exclude to isolate the fluid. Smaller Voxel Size increases surface resolution. Influence Scale controls how neighboring contributions join.

- Reduce smoothing when fine droplets disappear. In Export retain Color for particle-driven shading and Velocity for motion blur. Mesh refinement cannot recover missing particle motion.
