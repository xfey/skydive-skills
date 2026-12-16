---
name: minecraft-piston-movement
title: "Piston limits and sticky movement"
description: "Count moved blocks and predict what returns on retraction."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Piston", "Slime Block", "Honey Block", "Sticky Piston"]
sources:
  - title: "Minecraft Wiki · Piston"
    url: "https://minecraft.wiki/w/Piston"
  - title: "Minecraft Wiki · Slime Block"
    url: "https://minecraft.wiki/w/Slime_Block"
  - title: "Minecraft Wiki · Honey Block"
    url: "https://minecraft.wiki/w/Honey_Block"
---

# Piston limits and sticky movement

Place a piston with its wooden face toward the moving blocks. Apply power to extend the head one block and remove power to retract.

- A normal piston leaves pushed blocks in place. A **Sticky Piston** normally pulls the movable block touching its extended face back one space.

- The move limit is 12 blocks in total. A line of 13 or an immovable block such as obsidian in the path stops extension.

![12 movable · Extends one block · 13 movable · Extension blocked](./assets/piston-movement.svg)

- Slime and honey blocks carry attached movable neighbors. Count connected side branches toward the same limit. Slime and honey do not stick to each other.

- Glazed terracotta can be pushed without adhering to slime or honey. In Java, ordinary storage chests cannot be moved by pistons. Bedrock moves many block entities.

- In Java, a one-redstone-tick pulse can make a sticky piston leave its block behind. Lengthen the pulse for ordinary pullback. Bedrock timing differs.
