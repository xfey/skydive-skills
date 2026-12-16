---
name: blender-rigid-body-stack
title: "Rigid body collision shapes, substeps and solver iterations"
description: "Separate missed collisions from unstable contacts and cache the rigid body world."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Rigid body collision shapes, substeps and solver iterations

The collision proxy determines contact geometry. Visual detail can remain independent of simulation complexity.

- Apply **Ctrl+A → Scale** before tuning margins. Place the origin at the intended center of mass for convex hulls. Avoid initial penetration.

- In **Physics Properties → Rigid Body** choose **Passive** for fixed colliders or **Active** for simulated motion. Choose **Box** for rectangular bounds.

- **Convex Hull** wraps irregular solids but bridges openings. A passive **Mesh** follows concave surfaces at higher cost.

![Collision shapes · Convex hull bridges gap · Mesh retains recess](./assets/setup-hull.svg)

- In `Scene → Rigid Body World` try **Substeps Per Frame 10 → 20** for tunneling. Smaller time steps catch fast contact with thin walls.

- If contacts jitter under load, raise **Solver Iterations 10 → 25**. Inspect the initial frame for overlapping collision margins before adding more iterations.

- Set `Rigid Body World → Cache` to **1–180**, return to the start and **Bake**. After changing mass or shape use **Delete Bake** and solve again from frame 1.

![Stability controls · Missed contact / substeps · Stack jitter / iterations · World cache / 1–180](./assets/result-stack.svg)
