---
name: blender-cloth-pinned-drape
title: "Drape pinned cloth over a collider and bake the folds"
description: "Use a graded pin group and collision distances appropriate to the grid, then cache a stable drape."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Drape pinned cloth over a collider and bake the folds

For a hanging banner use a 1 m square grid with roughly 2 cm spacing and a rounded rail in its swing path.

1. Apply scale to both objects. In Edit Mode assign the top row to **Pins** at weight **1**, and the next row at **0.4** via `Object Data → Vertex Groups → Assign`.
2. Enable **Physics → Collision** on the rail. Start with the fabric clear of its collision shell. Enable **Cloth** on the grid and select **Shape → Pin Group → Pins**.
3. Start with **Quality Steps 8** and **Object Collisions → Distance 0.005 m**. For folds touching each other enable **Self Collisions** and try **0.004 m**.

![Pin weights · Top row · 1.0 · Transition · 0.4](./assets/setup-cloth.svg)

4. Play from frame **1**. Exploding folds at rest often indicate initial overlap or an excessive self-collision distance. For fast impacts raise quality before thickening the collision shell.
5. Put **Subdivision Surface** and **Solidify** after Cloth for smooth, thick fabric without solving both sides of the shell.
6. Set `Cloth → Cache` to **1–120**, return to frame 1 and click **Bake** in Object Mode. Use **Delete Bake** before changing Pins or collision settings and rebake.

![Fabric evaluation · Cloth / single sheet · Subdivision Surface · Solidify / thickness](./assets/result-stack.svg)
