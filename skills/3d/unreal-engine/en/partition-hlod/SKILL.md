---
name: unreal-engine-partition-hlod
title: "World Partition HLOD proxy layers"
description: "Keep distant static geometry visible after its source cells unload."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["HLOD Layer", "Instancing", "Build HLODs"]
sources:
  - title: "Epic Games · World Partition - Hierarchical Level of Detail in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · World Partition in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# World Partition HLOD proxy layers

**Content Browser → Add → Miscellaneous → HLOD Layer**

Keep distant static geometry visible after its source cells unload.

- Set **Layer Type → Instancing** for repeated meshes using their lowest-detail LOD. Material variation can limit batching.

- **Merged Mesh** combines assets. **Simplified Mesh** also reduces geometry. Inspect material baking and texture resolution for loss of distant silhouettes or color.

- Assign **HLOD Layer** on eligible static actors and enable **Include Actor in HLOD**. Use the world's default HLOD layer for unassigned participants.

![Instances / Reuse · Merge / Combine · Simplify / Reduce](./assets/controls.svg)

- With Spatial Hash, tune the proxy layer's Cell Size and Loading Range. Runtime Hash Set uses the partition's HLOD setup for these distances.

- Choose **Build → Build HLODs** after changing sources. In Play compare distant views with `wp.Runtime.HLOD 0` and restore with `wp.Runtime.HLOD 1`.
