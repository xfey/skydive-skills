---
name: minecraft-stack-splitting
title: "Split, drag and collect stacks"
description: "Predict how many items land in each slot and what remains on the cursor."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Inventory", "Controls", "Items", "Drag and split"]
sources:
  - title: "Minecraft Wiki · Inventory"
    url: "https://minecraft.wiki/w/Inventory"
  - title: "Minecraft Wiki · Controls"
    url: "https://minecraft.wiki/w/Controls"
---

# Split, drag and collect stacks

Press `E` or open a container. With an empty cursor, **left-click** lifts a stack and **right-click** lifts half rounded up.

- Right-click a stack of nine to carry five and leave four. With items on the cursor, right-click a compatible slot to place one.

- **Left-drag** across empty slots with a carried stack, then release. Each gets the same whole number. The remainder stays on the cursor.

![Ten items across three slots. Left drag gives three each with one left, right drag gives one each with seven left](./assets/stack-splitting.svg)

- **Right-drag** visits each distinct slot once, placing one per slot until the cursor empties. Returning over the same slot in that drag adds nothing.

- Double-click a matching stack with the left button to collect up to one full stack from accessible slots. Different item components can prevent merging.

- An almost full slot only accepts its remaining capacity. In Creative, middle-drag with a carried item fills eligible slots with full copies.
