---
name: unreal-engine-asset-discovery
title: "Filters, collections and dependency size"
description: "Find related assets and trace which dependencies account for the selected asset's footprint."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Content Browser", "Collections", "Reference Viewer", "Size Map"]
sources:
  - title: "Epic Games · Filters and Collections in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/filters-and-collections-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Reference Viewer in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/reference-viewer-in-unreal-engine?application_version=5.6"
---

# Filters, collections and dependency size

**Window → Content Browser → Content Browser 1 → Filters**

Find related assets and trace which dependencies account for the selected asset's footprint.

- Choose a Sources folder and add asset type filters. Multiple type filters widen the type match. Search text narrows the resulting set.

- Create a **Collection** and drag assets onto it to store membership without relocating files. Use **Save Search** for a dynamic collection that reevaluates a query.

- Right-click an asset → **Reference Viewer**. Referencers appear left of the root and dependencies to the right. Double-click a node to recenter.

![Collection / Members · References / Direction · Size Map / Footprint](./assets/controls.svg)

- Raise **Search Depth Limit** for longer chains or **Search Breadth Limit** for truncated columns. Toggle hard and soft references separately.

- Right-click → **Size Map**. Switch between Disk Size and Memory Size where available. Shared dependencies can appear in several investigations, so avoid summing independent maps.
