---
name: unreal-engine-usd-stage
title: "USD Stage composition and asset import"
description: "Inspect composed prims and choose when to create native Unreal assets."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["USD Stage", "Prim", "Layers"]
sources:
  - title: "Epic Games · Universal Scene Description in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/universal-scene-description-in-unreal-engine?application_version=5.6"
---

# USD Stage composition and asset import

**Edit → Plugins → USD Importer → restart → Window → Virtual Production → USD Stage**

Inspect composed prims and choose when to create native Unreal assets.

- Choose **File → Open** in USD Stage to load the root layer. The USD Stage Actor represents the stage in the current level.

- Expand the prim hierarchy. Select a prim to inspect attributes and variant sets. Changing a variant can replace a whole subtree.

- In **Layers** choose the edit target before authoring overrides. A stronger opinion may hide edits written to a weaker layer.

![Prims / Hierarchy · Layers / Overrides · Import / Native assets](./assets/controls.svg)

- Stage edits can affect external USD files. Save intended layer changes explicitly. Saving a level alone does not archive the source stage.

- **Actions → Import** converts stage data to assets and level actors. Content Browser → Import creates assets only. Set the destination and import categories accordingly.
