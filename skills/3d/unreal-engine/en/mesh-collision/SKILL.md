---
name: unreal-engine-mesh-collision
title: "Simple collision primitives and convex decomposition"
description: "Fit inexpensive collision around concave static meshes without sealing important openings."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Auto Convex Collision", "Simple Collision", "Hull Count"]
sources:
  - title: "Epic Games · Setting Up Collisions With Static Meshes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-collisions-with-static-meshes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Add a Collision Hull to a Static Mesh Using the Auto Convex Collision Tool in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/add-a-collision-hull-to-a-static-mesh-using-the-auto-convex-collision-tool-in-unreal-engine?application_version=5.6"
---

# Simple collision primitives and convex decomposition

**Static Mesh Editor → Collision → Add Box Simplified Collision**

Fit inexpensive collision around concave static meshes without sealing important openings.

- Enable **Show → Simple Collision**. Choose a box, sphere or capsule, select its wire outline and use W/E/R to position and size it.

- Adding a primitive accumulates shapes. Place several around a gap, or use **Remove Collision** before rebuilding from scratch.

- **Collision → Auto Convex Collision** decomposes the surface into convex pieces. One convex hull spans any recess between extreme points.

![Primitive / One shape · Hulls / Several pieces · Complex / Triangles](./assets/controls.svg)

- Raise **Hull Count** for more pieces, **Max Hull Verts** for finer individual contours and **Hull Precision** for finer voxel sampling. Click Apply.

- Toggle Complex Collision to compare against triangles. **Use Complex Collision As Simple** prevents the mesh itself from simulating as a dynamic rigid body.
