---
name: blender-cloth-pinned-drape
title: "Cloth pin weights, collision distances and cache order"
description: "Control attachment strength per vertex and separate collision resolution from render thickness."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["cloth", "Pin Group", "collision", "cache", "bake"]
sources:
  - title: "Blender 4.5 · Shape"
    url: "https://docs.blender.org/manual/en/4.5/physics/cloth/settings/shape.html"
  - title: "Blender 4.5 · Collisions"
    url: "https://docs.blender.org/manual/en/4.5/physics/cloth/settings/collisions.html"
  - title: "Blender 4.5 · Baking Physics Simulations"
    url: "https://docs.blender.org/manual/en/4.5/physics/baking.html"
---

# Cloth pin weights, collision distances and cache order

Pin weights pull vertices toward their input positions. Modifiers above Cloth can animate those positions.

- Apply scale with **Ctrl+A → Scale**. In Edit Mode use `Object Data → Vertex Groups → Assign`. Set anchors to **1**, transitional vertices to **0.4** and leave free vertices unassigned.

- On the collider enable **Physics → Collision**. On the deforming mesh enable **Cloth** and assign the group in **Shape → Pin Group**. Leave clearance at the simulation start.

- For **20 mm** vertex spacing try **Quality Steps 8**, **Collisions → Object Collisions → Distance 5 mm**. Enable **Self Collisions** for interacting folds and start around **4 mm**.

![Pin weights · Top row · 1.0 · Transition · 0.4](./assets/setup-cloth.svg)

- Play from frame **1**. Exploding folds at rest often indicate initial overlap or an excessive self-collision distance. For fast impacts raise quality before thickening the collision shell.

- Put **Subdivision Surface** and **Solidify** after Cloth for smooth, thick fabric without solving both sides of the shell.

- Set the frame range in **Cloth → Cache** and click **Bake** in Object Mode. Use **Delete Bake** before changing weights or collisions.

![Fabric evaluation · Cloth / single sheet · Subdivision Surface · Solidify / thickness](./assets/result-stack.svg)
