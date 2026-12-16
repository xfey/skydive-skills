---
name: unreal-engine-scene-statistics
title: "Scene statistics and cooked asset audits"
description: "Distinguish loaded scene resources, lighting build cost and packaged asset size."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Statistics", "Texture Stats", "Primitive Stats", "Lighting Build Info", "Asset Audit"]
sources:
  - title: "Epic Games · Level Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/level-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Asset Management in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Stat Commands in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
---

# Scene statistics and cooked asset audits

**Level Editor → Tools → Audit → Statistics**

Distinguish loaded scene resources, lighting build cost and packaged asset size.

- Open the report dropdown and choose **Primitive Stats**. Pick the loaded level or selection scope where offered. Refresh after loading different World Partition regions.

- Sort by instance count and instanced triangles to find repeated geometry. Inspect sections and materials alongside draw counts from `stat rhi`.

- Choose **Texture Stats**. Compare current and fully loaded memory, dimensions and texture group. Current residency changes with streaming.

![Textures / Resident · Primitives / Instances · Asset Audit / Disk](./assets/controls.svg)

- After a static lighting build choose **Lighting Build Info** for per-object build cost and lightmap usage. A dynamic-only Lumen scene has no comparable bake results.

- Use **Tools → Audit → Asset Audit** and select a cooked platform for disk estimates. **Size Map** on an asset exposes dependencies contributing to the total.

- The audit views describe different scopes. Texture streaming changes resident memory without rewriting cooked bytes. Re-cook after compression changes to refresh the disk comparison.
