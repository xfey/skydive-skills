---
name: minecraft-hopper-transfer
title: "Hopper direction and locking"
description: "Separate the hopper’s own transfers from neighboring pushes and pulls."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Hopper", "Redstone circuits", "Redstone", "Locking"]
sources:
  - title: "Minecraft Wiki · Hopper"
    url: "https://minecraft.wiki/w/Hopper"
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
---

# Hopper direction and locking

Sneak while placing a **Hopper** against a container to avoid opening it. The narrow spout points toward the destination and can face sideways or down.

- Open the hopper to inspect five slots. It pulls from an inventory directly above or collects loose items in its pickup area when unobstructed.

- An enabled hopper pushes into the inventory at its spout. A sideways hopper still pulls from above. It cannot pull from a chest beside it.

![Above · Pull down · Hopper · 5 slots · Spout · Push to target](./assets/hopper-transfer.svg)

- A normal container transfer moves one item on an eight-game-tick cooldown, about 2.5 items per second. Loose item entities can enter as stacks.

- Power the hopper with redstone to lock its own push, pull and pickup. Java’s targeted block data shows `enabled: false` while locked.

- Another hopper can still push into a locked hopper or pull from it. To stop a vertical outlet, control the lower extracting hopper as well.
