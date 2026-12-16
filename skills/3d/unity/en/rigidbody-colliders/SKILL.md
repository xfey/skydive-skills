---
name: unity-rigidbody-colliders
title: "Rigidbody interpolation, collision modes and compound shapes"
description: "Choose a motion authority, assemble one rigid body from simple shapes and reduce tunneling."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rigidbody", "Compound Collider", "Interpolation", "CCD"]
sources:
  - title: "Unity 6 · Rigidbody component reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-Rigidbody.html"
  - title: "Unity 6 · Create a compound collider"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/create-compound-collider.html"
  - title: "Unity 6 · Choose a collision detection mode"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/choose-collision-detection-mode.html"
---

# Rigidbody interpolation, collision modes and compound shapes

**Inspector → Add Component → Physics → Rigidbody**

Choose a motion authority, assemble one rigid body from simple shapes and reduce tunneling.

- With **Is Kinematic** off, mass, gravity and contacts drive motion. Enable it for an animation-driven body that still affects dynamic bodies.

- Add Box, Sphere or Capsule Colliders on children under one root Rigidbody. Adding a child Rigidbody creates another body and separates its shapes.

- Use **Edit Collider** to fit shapes. A dynamic Mesh Collider needs **Convex**. Combine primitives to preserve concavities lost by a single convex hull.

![Compound One body · Discrete Step samples · Continuous Swept path](./assets/controls.svg)

- **Interpolate** smooths the render pose from past physics poses with one simulation-step delay. **Extrapolate** predicts and may overshoot impacts.

- Start with **Discrete**. For fast bodies try **Continuous Speculative**, also usable on kinematic bodies. Predicted contacts may appear early.

- For sweep-based detection use **Continuous** against static geometry and **Continuous Dynamic** against compatible continuous bodies. Sweep tests miss pure rotation.
