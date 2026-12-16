---
name: minecraft-container-transfer
title: "Quick moves and matching stacks"
description: "Route stacks between storage, equipment and station slots."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Inventory", "Chest", "Controls", "Shift+Click"]
sources:
  - title: "Minecraft Wiki · Inventory"
    url: "https://minecraft.wiki/w/Inventory"
  - title: "Minecraft Wiki · Chest"
    url: "https://minecraft.wiki/w/Chest"
  - title: "Minecraft Wiki · Controls"
    url: "https://minecraft.wiki/w/Controls"
---

# Quick moves and matching stacks

Right-click a chest with **Use Item/Place Block**. Its storage rows appear above the player’s 27 inventory slots and nine hotbar slots.

- `Shift+Click` a stack to move it to the opposite inventory. Compatible partial stacks fill first where possible, then empty slots.

- To move all matching stacks, pick up an item, then hold `Shift` and double-left-click a stack of the desired type on the source side.

![Shift + click · One stack across · Shift + double-click · Matching stacks across](./assets/container-transfer.svg)

- The carried item stays on the cursor. If the destination runs out of space, excess items remain on the source side.

- In the player inventory alone, quick move usually switches between storage and hotbar. Equipment can instead enter its empty armor slot.

- Stations apply slot rules. A furnace sends fuel below and smeltable input above. Shift-clicking a crafting result can consume ingredients for multiple batches.
