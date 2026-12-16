---
name: minecraft-fill-regions
title: "Fill corners, filters and shells"
description: "Compute inclusive volume and choose which existing blocks to replace."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Commands/fill", "Block states", "Commands", "/fill"]
sources:
  - title: "Minecraft Wiki · Commands/fill"
    url: "https://minecraft.wiki/w/Commands/fill"
  - title: "Minecraft Wiki · Block states"
    url: "https://minecraft.wiki/w/Block_states"
---

# Fill corners, filters and shells

In Java chat enter `/fill` followed by two opposite block corners and a block ID. Use the targeted block line in `F3` to read exact corners.

- Each dimension is `abs(end − start) + 1`. From `0 64 0` to `4 66 2` spans 5 × 3 × 3 = 45 blocks because both ends count.

- `/fill 0 64 0 4 66 2 minecraft:stone keep` fills only air. Omitting the mode normally replaces all blocks in the box.

![outline · Keep center · hollow · Air inside](./assets/fill-regions.svg)

- `replace minecraft:dirt` after the new block ID selects dirt as the old block. A state such as `minecraft:oak_log[axis=x]` sets the new orientation.

- `outline` changes the boundary and keeps the interior. `hollow` also clears the interior to air. `destroy` breaks old blocks with applicable drops.

- Java 1.21.8 normally limits the selection to 32,768 blocks via `commandModificationBlockLimit`. Split oversized boxes and keep both corners in loaded chunks.
