---
name: unreal-engine-pcg-graph
title: "PCG surface sampling, point transforms and spawning"
description: "Trace how PCG Graph nodes convert bounded landscape data into mesh instances."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["PCG Graph", "Surface Sampler", "Static Mesh Spawner"]
sources:
  - title: "Epic Games · Procedural Content Generation Overview"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview?application_version=5.6"
  - title: "Epic Games · Procedural Content Generation Framework Node Reference in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine?application_version=5.6"
---

# PCG surface sampling, point transforms and spawning

**Edit → Plugins → Procedural Content Generation Framework → restart → Content Browser → Add → PCG → PCG Graph**

Trace how PCG Graph nodes convert bounded landscape data into mesh instances.

- Drag the graph into the level to create a PCG Volume. Size it to intersect the source surface and open the graph.

- Wire **Get Landscape Data → Surface Sampler**. Set Points Per Squared Meter and Point Extents. Larger point bounds constrain possible spacing.

- Select the sampler and press **D** to debug its output. Choose the volume's component as the debug object. Use **Generate** in Details to refresh.

![Landscape / Surface · Sampler / Points · Spawner / Instances](./assets/controls.svg)

- Insert **Density Filter** to keep a density interval and **Transform Points** for rotation or scale ranges. Change Seed to vary repeatable random placement.

- Connect **Static Mesh Spawner**, add weighted Mesh Entries and assign meshes. Disable node debug to see instances clearly. **Cleanup** removes generated output.
