---
name: unity-physics-materials
title: "Physics Material friction, bounce and combine rules"
description: "Predict how two contacting collider materials determine friction and rebound."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Physics Material", "Friction", "Bounciness", "Combine"]
sources:
  - title: "Unity 6 · Create and apply a custom Physics Material"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/create-apply-physics-material.html"
  - title: "Unity 6 · Physics Material asset reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-PhysicsMaterial.html"
---

# Physics Material friction, bounce and combine rules

**Assets → Create → Physics Material**

Predict how two contacting collider materials determine friction and rebound.

- Select the 3D material asset. Assign it to **Collider → Material** on the physical surface. Mesh Renderer materials affect appearance separately.

- **Static Friction** resists the start of sliding. **Dynamic Friction** resists continued sliding. Tune both on a consistent incline.

- **Bounciness** runs from 0 for no intended rebound to 1 for near-elastic response. Solver limits can change the observed height.

![Average 0.5 · Multiply 0.16 · Maximum 0.8](./assets/controls.svg)

- Set **Friction Combine** and **Bounce Combine** independently. Average takes the mean, Multiply takes the product and Minimum or Maximum selects one extreme.

- For values 0.2 and 0.8, Average gives 0.5 and Multiply gives 0.16. Different combine choices resolve in descending priority Maximum, Multiply, Minimum, Average.

- Inspect both contacting colliders. Editing the shared asset affects every collider referencing it. Low-speed bounces also depend on **Project Settings → Physics → Bounce Threshold**.
