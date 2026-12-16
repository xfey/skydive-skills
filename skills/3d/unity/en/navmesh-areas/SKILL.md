---
name: unity-navmesh-areas
title: "Navigation area costs, links and obstacle carving"
description: "Distinguish route preference from prohibition and local avoidance from path replanning."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["NavMesh", "Area Mask", "NavMesh Link", "Carve"]
sources:
  - title: "AI Navigation 2.0 · Navigation Areas and Costs"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html"
  - title: "AI Navigation 2.0 · NavMesh Obstacle component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshObstacle.html"
  - title: "AI Navigation 2.0 · NavMesh Link component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshLink.html"
---

# Navigation area costs, links and obstacle carving

**Window → AI → Navigation → Areas**

Distinguish route preference from prohibition and local avoidance from path replanning.

- Name an area and set its cost. A path segment contributes roughly distance × area cost. A cost of 3 makes 4 units cost about 12.

- Add **NavMesh Modifier** and enable **Override Area**, or use **NavMesh Modifier Volume** to mark a region. Rebake the NavMesh Surface.

- In **NavMesh Agent → Area Mask** exclude a type to prevent traversal. A high cost merely discourages it.

![Cost Route preference · Link Connect islands · Carve Remove area](./assets/controls.svg)

- Add **NavMesh Link** across disconnected regions. Place Start and End on compatible surfaces and set Agent Type, Width, Area Type and Bidirectional.

- A **NavMesh Obstacle** without Carve participates in local avoidance. **Carve** cuts a hole in the mesh so paths can go around the blocked region.

- With **Carve Only Stationary**, movement beyond Move Threshold removes the hole. It returns after Time To Stationary elapses without significant movement.
