---
name: cinema-4d-mograph-selection-cache
title: "MoGraph selection, painted weights and cache playback"
description: "Restrict effectors per clone and bake the resulting transforms for deterministic playback."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoGraph Selection", "MoGraph Weightmap", "MoGraph Cache"]
sources:
  - title: "Cinema 4D 2026 · MoGraph Selection · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMGSELECTION-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · MoGraph Weightmap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMGWEIGHT.html"
  - title: "Cinema 4D 2026 · MoGraph Cache · Build"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMOGRAPH_CACHE-MGCACHETAG_GROUP_BUILD.html"
  - title: "Cinema 4D 2026 · MoGraph Cache · Playback"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TMOGRAPH_CACHE-MGCACHETAG_GROUP_PLAYBACK.html"
---

# MoGraph selection, painted weights and cache playback

Restrict effectors per clone and bake the resulting transforms for deterministic playback.

- Select a Cloner and use **⇧C → MoGraph Selection** to mark clones. Drag its tag into **Effector → Selection**. Only marked indices respond.

- Use **MoGraph Weight Paintbrush** for graded influence. Drag the Weightmap tag into the same slot. A 25% weight scales an 80 cm offset to 20 cm at full strength.

![MoGraph Selection (0 or 1) → MoGraph Weightmap (0% … 100%) → MoGraph Cache (Range → Bake)](./assets/controls.svg)

- Attach **MoGraph Cache** to the generator. In **Build** choose Range and Bake for animation or Bake Frame for a single state. Bake to file stores the cache externally.

- In **Playback** set Offset and Loop. Disable playback before revising the stack. Changing the count or order can remap selected indices, so refresh the masks before rebaking.
