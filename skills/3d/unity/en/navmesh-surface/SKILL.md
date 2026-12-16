---
name: unity-navmesh-surface
title: "NavMesh Surface collection and agent clearance"
description: "Bake traversal clearance from an agent type and constrain the geometry included by each surface."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["AI Navigation", "NavMeshSurface", "Agent Type", "Voxel Size"]
sources:
  - title: "AI Navigation 2.0 · NavMesh Surface component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshSurface.html"
  - title: "AI Navigation 2.0 · Navigation window"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavigationWindow.html"
---

# NavMesh Surface collection and agent clearance

**Window → AI → Navigation → Agents**

Bake traversal clearance from an agent type and constrain the geometry included by each surface.

- With AI Navigation 2.x installed, create an Agent Type. Radius offsets walkable edges and Height sets headroom.

- **Step Height** governs climbable height changes. **Max Slope** limits walkable incline. Different clearances need separately baked types.

- Add **Navigation → NavMesh Surface** in Inspector and choose **Agent Type**. Match it on the NavMesh Agent component.

![Collect Layer subset · Radius Edge clearance · Bake Walkable area](./assets/controls.svg)

- Set **Collect Objects** to All, Volume or Current Object Hierarchy. Use **Include Layers** to narrow geometry further.

- **Use Geometry** chooses Render Meshes or Physics Colliders. Coarse colliders can close a visible gap. Smaller **Override Voxel Size** resolves finer passages at increased bake cost.

- Click **Bake** on the component. Inspect blue coverage in the Navigation overlay. Changing only the runtime agent radius cannot reopen a baked narrow passage.
