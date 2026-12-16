---
name: cinema-4d-rigid-body-trigger
title: "Rigid Body collision shapes and animation handoff"
description: "Choose a collision proxy and specify when keyframed motion hands control to dynamics."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rigid Body", "Bullet", "XPBD", "Immediately", "At Velocity Peak", "On Collision"]
sources:
  - title: "Cinema 4D 2026 · Rigid Body · Collider"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TRIGIDBODY-RIGIDBODY_PBD_COLLISION_GROUP.html"
  - title: "Cinema 4D 2026 · Rigid Body · Dynamics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TRIGIDBODY-RIGIDBODY_PBD_CUSTOM_START_GROUP.html"
  - title: "Cinema 4D 2026 · Dynamics Body Tag · Dynamics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNRIGIDBODYTAG-RIGID_BODY_GROUP_DYNAMICS.html"
  - title: "Cinema 4D 2026 · Dynamics Body Tag · Collision"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNRIGIDBODYTAG-RIGID_BODY_GROUP_COLLISION.html"
---

# Rigid Body collision shapes and animation handoff

Choose a collision proxy and specify when keyframed motion hands control to dynamics.

- Use **Simulation Tags → Rigid Body** for unified XPBD. Older Bullet scenes use **Dynamics Body → Collision**. Keep participants in one solver since the two systems have separate collision worlds.

- In **Collider → Collision Shapes** use Sphere or Box for simple proxies, Convex Hulls for solid outlines and Triangle Mesh for detailed recesses. Margin can change apparent clearance.

![Immediately (Start frame) · At Velocity Peak (First peak) · On Collision (Velocity threshold)](./assets/controls.svg)

- Under **Dynamics → Trigger**, Immediately starts at the initial frame. At Velocity Peak transfers an animation at its first speed maximum. On Collision waits for contact above Trigger Velocity Threshold.

- Enable **Custom Initial Velocity** for an explicit direction and speed. Object Coordinates rotates the launch direction with the object. Angular velocity has its own axis and speed.
