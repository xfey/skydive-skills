---
name: unity-vfx-contexts
title: "Visual Effect Graph contexts, capacity and bounds"
description: "Follow particle data through GPU contexts and diagnose clipping caused by undersized bounds."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["VFX Graph", "Spawn", "Initialize", "Update", "Output"]
sources:
  - title: "Visual Effect Graph 17 · Getting Started"
    url: "https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/GettingStarted.html"
  - title: "Visual Effect Graph 17 · Contexts"
    url: "https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/Contexts.html"
---

# Visual Effect Graph contexts, capacity and bounds

**Assets → Create → Visual Effects → Visual Effect Graph**

Follow particle data through GPU contexts and diagnose clipping caused by undersized bounds.

- With Visual Effect Graph installed, start from a particle template. Drag the asset into Scene to create a Visual Effect component.

- Double-click the graph and attach the scene instance for live controls. Vertical flow links connect contexts. Horizontal ports carry typed values.

- In **Spawn** add a **Constant Spawn Rate** block using Space. **Initialize Particle** sets initial position, velocity and lifetime once per particle.

![Spawn Rate · Initialize Capacity · Update → Output Motion · draw](./assets/controls.svg)

- Set **Capacity** above expected concurrent particles including bursts. With manual **Bounds**, enclose the full motion envelope to avoid premature culling.

- **Update Particle** evaluates blocks such as Gravity every simulation step. **Output Particle Quad** defines rendering, texture and blending.

- Expose a Float in **Blackboard**, connect it to Rate, save and adjust the component override. Reinitialize the attached effect to replay the start.
