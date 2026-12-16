---
name: blender-fluid-domain-flow
title: "Fluid domains, flow behavior and adaptive time steps"
description: "Match domain resolution to source thickness and adjust solver steps for fast flows and obstacles."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Fluid", "Domain", "Flow", "Effector", "CFL"]
sources:
  - title: "Blender 4.5 · Settings"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/domain/settings.html"
  - title: "Blender 4.5 · Flow"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/flow.html"
  - title: "Blender 4.5 · Effector"
    url: "https://docs.blender.org/manual/en/4.5/physics/fluid/type/effector.html"
---

# Fluid domains, flow behavior and adaptive time steps

A domain defines the simulation grid. Flows add or remove material inside that grid and effectors constrain its motion.

- Apply scale with **Ctrl+A → Scale**. On the enclosing mesh choose **Physics Properties → Fluid → Type → Domain**. Pick **Gas** or **Liquid** and keep the source inside the bounds.

- Cell size is approximately the longest domain side divided by **Resolution Divisions**. At 4 m and 128 divisions each cell is about 3.1 cm. Give emitters several cells of thickness.

- On the source choose **Fluid → Flow** and a matching **Flow Type**. **Geometry** seeds an initial volume, **Inflow** emits continuously and **Outflow** removes fluid.

![Cells across the same source](./assets/controls.svg)

- For obstacles choose **Fluid → Effector → Collision**. Increase **Surface Thickness** for thin barriers, allowing for the added clearance at narrow gaps.

- Under domain **Settings** enable **Adaptive Time Steps**. Reduce **CFL Number** and raise **Timesteps Maximum** when fast motion crosses barriers in one step. Changing grid or timing requires a fresh cache.
