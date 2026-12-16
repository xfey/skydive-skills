---
name: unreal-engine-partition-streaming
title: "World Partition regions and streaming sources"
description: "Load cells for editing and configure which cells follow a runtime viewpoint."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["World Partition", "Loading Range", "Streaming Source"]
sources:
  - title: "Epic Games · World Partition in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# World Partition regions and streaming sources

**Window → World Partition → World Partition Editor**

Load cells for editing and configure which cells follow a runtime viewpoint.

- Drag a rectangle on the grid (hold Shift to align it to cells), right-click → **Load Region from Selection**. Select the region and choose **Unload Selected Regions** to release it.

- In **World Settings → World Partition** enable streaming. **Cell Size** controls subdivision and **Loading Range** sets source reach in world units.

- On an actor, clear **Is Spatially Loaded** to ignore distance. Runtime Data Layers can still gate loading. Hard references can bundle actors together.

![Grid / Edit region · Radius / Load cells · Source / Follow player](./assets/controls.svg)

- Player Controllers normally supply a source. Add a **World Partition Streaming Source** component for another location. Set Target State to Loaded for prefetch or Activated for visibility.

- In Play use `wp.Runtime.ToggleDrawRuntimeHash2D` for the spatial hash overlay. Moving the source tests runtime coverage independently of the editor's loaded rectangle.

- Double-click the grid to move viewport cameras there. **⇧+double-click (Shift+double-click)** starts Play In Editor at that point.
