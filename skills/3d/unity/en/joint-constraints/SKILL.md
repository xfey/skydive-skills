---
name: unity-joint-constraints
title: "Hinge anchors, angular limits and configurable joints"
description: "Align two body frames, limit an angular arc and separate passive constraints from drives."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Hinge Joint", "Connected Body", "Limits", "Configurable Joint"]
sources:
  - title: "Unity 6 · Hinge Joint component reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-HingeJoint.html"
  - title: "Unity 6 · Configurable Joint component reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-ConfigurableJoint.html"
---

# Hinge anchors, angular limits and configurable joints

**Inspector → Add Component → Physics → Hinge Joint**

Align two body frames, limit an angular arc and separate passive constraints from drives.

- Set **Connected Body** to another Rigidbody. Leave it empty for a joint anchored to the world.

- **Anchor** and **Axis** use the owning body's local space. Align the Scene handle with the pivot and choose the shaft direction.

- **Auto Configure Connected Anchor** derives the counterpart. Disable it for explicit coordinates in the connected body's space or world coordinates when unconnected.

![Anchor Paired points · Limits Min → Max · Joint frame Local axes](./assets/controls.svg)

- Enable **Use Limits** and set Min and Max in degrees. Start inside the permitted arc to avoid a correction impulse at simulation start.

- Choose **Use Spring** for Target Position with Damper or **Use Motor** for Target Velocity with a force cap. Use one drive at a time.

- For several degrees of freedom use **Configurable Joint**. Axis and Secondary Axis define its frame. Set individual linear and angular motions to Locked, Limited or Free.
