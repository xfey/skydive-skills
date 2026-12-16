---
name: blender-geometry-nodes-simulation-zone
title: "Geometry Nodes Simulation Zone state, Delta Time and baking"
description: "Initialize persistent geometry, update it with time-scaled motion and bake for nonsequential rendering."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Simulation Zone", "Delta Time", "Bake"]
sources:
  - title: "Blender 4.5 · Simulation Zone"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/simulation/simulation_zone.html"
  - title: "Blender 4.5 · Baking"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/baking.html"
  - title: "Blender 4.5 · Set Position Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/write/set_position.html"
---

# Geometry Nodes Simulation Zone state, Delta Time and baking

Simulation carries its previous output into the next time step. The zone requires a modifier node group.

- In **Geometry Nodes** use **Shift+A → Simulation Zone**. Route geometry through **Simulation Input → Set Position → Simulation Output** to Group Output.

- Input state sockets initialize once. Wire an animated control directly from outside to an interior node to evaluate it each step. Add persistent values through the blank state socket.

- Use **Vector Math → Scale** with velocity and **Delta Time**, then feed **Set Position → Offset**. At 24 fps, 2.4 m/s advances **0.1 m** per full frame.

![State carried between time steps](./assets/controls.svg)

- **Skip** passes the incoming state through unchanged. Anonymous attributes needed later must be explicitly included in the state. Scrub cached frames after playing from the start.

- Save the blend-file, select the simulated objects and use **Physics Properties → Simulation Nodes → Bake** (**Bake Selected** for multiple objects). Delete the bake before changing initial geometry or timing.
