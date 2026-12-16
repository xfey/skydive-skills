---
name: unity-collision-layers
title: "Physics Layer Collision Matrix and collider overrides"
description: "Filter 3D contact pairs globally, then inspect per-collider exceptions and trigger behavior."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Physics", "Layer Collision Matrix", "Collider", "Layer Overrides"]
sources:
  - title: "Unity 6 · Layer-based collision detection"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/LayerBasedCollision.html"
  - title: "Unity 6 · Physics"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-PhysicsManager.html"
---

# Physics Layer Collision Matrix and collider overrides

**Edit → Project Settings → Tags and Layers → Layers**

Filter 3D contact pairs globally, then inspect per-collider exceptions and trigger behavior.

- Name user layers. Assign a **Layer** at the top of each GameObject Inspector. Confirm child assignments for compound colliders.

- Open **Project Settings → Physics → Layer Collision Matrix** for 3D. Physics 2D has an independent matrix.

- Each checkbox governs a symmetric pair. Clear the intersection to suppress interaction both ways. A diagonal cell controls same-layer contacts.

![Layer Object identity · Matrix Allowed pairs · Overrides Local exceptions](./assets/controls.svg)

- Expand **Collider → Layer Overrides**. **Include Layers** adds exceptions and **Exclude Layers** removes pairs for that collider.

- For conflicting collider decisions compare **Layer Override Priority**. Higher wins. Equal conflicting priorities suppress contact.

- **Is Trigger** changes an allowed overlap to a trigger without solid response. Use **Window → Analysis → Physics Debugger** to inspect actual shapes.
