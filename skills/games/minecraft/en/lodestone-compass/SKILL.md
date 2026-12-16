---
name: minecraft-lodestone-compass
title: "Compass targets and dimensions"
description: "Distinguish world spawn, a bound lodestone and the last death position."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Compass", "Lodestone", "Recovery Compass", "World spawn"]
sources:
  - title: "Minecraft Wiki · Compass"
    url: "https://minecraft.wiki/w/Compass"
  - title: "Minecraft Wiki · Lodestone"
    url: "https://minecraft.wiki/w/Lodestone"
  - title: "Minecraft Wiki · Recovery Compass"
    url: "https://minecraft.wiki/w/Recovery_Compass"
---

# Compass targets and dimensions

An ordinary **Compass** points toward world spawn in the Overworld. Setting a bed or respawn anchor leaves this destination unchanged.

- Place a lodestone, hold a compass and use it on the block. The item becomes a **Lodestone Compass** bound to that position and dimension.

- A lodestone works in any vanilla dimension. The pointer tracks it only from within the same dimension. Cross-dimension readings spin.

![Compass · World spawn · Lodestone · Bound block · Recovery · Last death](./assets/lodestone-compass.svg)

- A broken target also causes unreliable spinning. Use the compass on an intact lodestone to bind it again. An anvil name helps distinguish several targets.

- A **Recovery Compass** follows the holder’s latest death location in that same dimension. It spins if the player has never died or is in another dimension.

- Compass needles indicate horizontal direction. For a vertically stacked destination, compare Y separately using `F3` in Java.
