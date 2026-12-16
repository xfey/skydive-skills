---
name: unreal-engine-niagara-gpu
title: "Niagara user bindings, GPU simulation and bounds"
description: "Expose instance controls and prevent off-screen culling of visible GPU particles."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Niagara", "User Parameters", "GPUCompute Sim", "Fixed Bounds"]
sources:
  - title: "Epic Games · Overview of Niagara Effects for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-niagara-effects-for-unreal-engine?application_version=5.5"
  - title: "Epic Games · Scalability and Best Practices for Niagara"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/scalability-and-best-practices-for-niagara?application_version=5.6"
---

# Niagara user bindings, GPU simulation and bounds

**Niagara System Editor → User Parameters → +**

Expose instance controls and prevent off-screen culling of visible GPU particles.

- Add a typed User parameter such as a float. In a module input dropdown choose **Link Inputs** and select the matching User value.

- Select the placed Niagara Component → **User Parameters** to override the system default on one instance. Reset the override to inherit changes.

- Open **Emitter Properties → Sim Target → GPUCompute Sim**. Resolve unsupported module warnings. System and emitter management still use CPU time.

![User / Instance · GPU / Simulate · Bounds / Cull](./assets/controls.svg)

- Use the bounds toolbar to calculate fixed bounds during representative playback or set **Fixed Bounds** Min and Max manually. Include maximum travel and particle size.

- Display bounds in the preview and orbit past the origin. Tight boxes can hide live particles, while huge boxes keep distant systems active.
