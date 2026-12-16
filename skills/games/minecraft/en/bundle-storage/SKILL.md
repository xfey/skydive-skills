---
name: minecraft-bundle-storage
title: "Bundle capacity and selection"
description: "Calculate mixed capacity and choose which stored stack comes out."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Bundle", "Inventory", "Items", "Stack limits"]
sources:
  - title: "Minecraft Wiki · Bundle"
    url: "https://minecraft.wiki/w/Bundle"
  - title: "Minecraft Wiki · Inventory"
    url: "https://minecraft.wiki/w/Inventory"
---

# Bundle capacity and selection

In `E`, carry a bundle on the cursor and right-click an item stack to insert what fits. Alternatively right-click the bundle with the items on the cursor.

- Capacity equals one normal stack. Each item uses `1 ÷ its stack limit` of the space. One egg takes as much room as four blocks of stone.

- A single unstackable tool fills an empty bundle. Nested bundles have extra overhead, and shulker boxes cannot go inside.

![32 stone and 8 eggs fill one bundle](./assets/bundle-storage.svg)

- Hover the bundle to see the fullness bar and a grid of contents. When the preview fills, a count indicates hidden items.

- Scroll over the bundle to highlight a visible stack, then right-click with an empty cursor to remove it. Without a selection, the newest stack comes out first.

- With the bundle in hand outside the inventory, use it to eject items into the world. Hold Use to continue emptying it.
