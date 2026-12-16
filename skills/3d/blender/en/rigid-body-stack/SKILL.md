---
name: blender-rigid-body-stack
title: "Settle and bake a rigid-body stack"
description: "Choose collision shapes, separate time resolution from solver iterations and cache a falling stack."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["rigid body", "collision", "solver", "cache", "simulation"]
sources:
  - title: "Blender 4.5 · Collisions"
    url: "https://docs.blender.org/manual/en/4.5/physics/rigid_body/properties/collisions.html"
  - title: "Blender 4.5 · Rigid Body World"
    url: "https://docs.blender.org/manual/en/4.5/physics/rigid_body/world.html"
  - title: "Blender 4.5 · Baking Physics Simulations"
    url: "https://docs.blender.org/manual/en/4.5/physics/baking.html"
---

# Settle and bake a rigid-body stack

Use a thick floor and a stack of 20 cm blocks. A box proxy matches each block even when its visible edges are beveled.

1. Apply scale with **Ctrl+A → Scale**. Center each block’s origin on its geometry and leave small gaps at frame **1**.
2. On the floor enable `Physics → Rigid Body`, **Type Passive**, **Shape Box**. Add **Active** bodies to the blocks with **Box**, starting at **1 kg** each.
3. Use **Convex Hull** for an irregular solid. A hull bridges openings. For a stationary hollow chute use a passive **Mesh** collider to preserve the channel.

![Collision shapes · Convex hull bridges gap · Mesh follows chute](./assets/setup-hull.svg)

4. In `Scene → Rigid Body World` try **Substeps Per Frame 10 → 20** for tunneling. Smaller time steps catch fast contact with thin walls.
5. If the pile jitters under load, raise **Solver Iterations 10 → 25**. Inspect the initial frame for overlapping collision margins before adding more iterations.
6. Set `Rigid Body World → Cache` to **1–180**, return to the start and **Bake**. After changing mass or shape use **Delete Bake** and solve again from frame 1.

![Stability controls · Missed contact / substeps · Stack jitter / iterations · World cache / 1–180](./assets/result-stack.svg)
