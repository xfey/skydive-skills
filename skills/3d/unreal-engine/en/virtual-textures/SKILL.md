---
name: unreal-engine-virtual-textures
title: "Streaming Virtual Texture conversion and samplers"
description: "Stream visible texture tiles and keep material sampler types consistent."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Virtual Texture Streaming", "Virtual Color", "Convert to Virtual Texture"]
sources:
  - title: "Epic Games · Streaming Virtual Texturing in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/streaming-virtual-texturing-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Texture Asset Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
---

# Streaming Virtual Texture conversion and samplers

**Project Settings → Engine → Rendering → Virtual Textures**

Stream visible texture tiles and keep material sampler types consistent.

- Enable **Virtual Texture Support** and restart. Streaming Virtual Texturing uses GPU feedback to request visible tiles from mip levels.

- Select textures in Content Browser → right-click → **Convert to Virtual Texture**. Inspect the size threshold and affected materials before confirming.

- Toggling **Virtual Texture Streaming** on an individual texture may leave incompatible samples. Select each Texture Sample and choose Virtual Color, Virtual Normal or the matching virtual type.

![Mip / Tile grid · Visible / Page requests · Sampler / Virtual type](./assets/controls.svg)

- Texture parameters inherit their sampler type from the base material. An instance cannot mix regular and virtual textures in one parameter slot.

- Use `stat virtualtexturing` and `stat virtualtexturememory` for page updates and pools. `r.VT.Borders 1` outlines tiles, 0 hides them.
