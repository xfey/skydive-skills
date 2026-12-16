---
name: minecraft-debug-screen
title: "F3 coordinates, biome and light"
description: "Read position, direction and light at the player’s feet."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Debug screen", "Coordinates", "Light", "F3"]
sources:
  - title: "Minecraft Wiki · Debug screen"
    url: "https://minecraft.wiki/w/Debug_screen"
  - title: "Minecraft Wiki · Coordinates"
    url: "https://minecraft.wiki/w/Coordinates"
  - title: "Minecraft Wiki · Light"
    url: "https://minecraft.wiki/w/Light"
---

# F3 coordinates, biome and light

Press `F3` in Java 1.21.8, adding `Fn` on Macs with media keys. **XYZ** is the precise feet position. **Block** is the containing block.

- Block coordinates round down on every axis. X = −0.2 lies in block −1. **Targeted Block** on the right is the block under the crosshair.

- **Facing** gives compass direction and rotation. East increases X, south increases Z, and Y increases upward. Looking down increases pitch.

![East increases X, south increases Z and up increases Y](./assets/debug-screen.svg)

- Read **Biome** at the current position. Java biomes can change vertically, so a cave and the surface above it may show different IDs.

- **Client Light** separates sky and block light on a 0–15 scale. A block-light value of zero still allows skylight, and spawning rules vary by mob.

- Reduced debug info can hide fields. Java 1.21.9 and later builds with Debug Options use `F3+F6` to configure entries. Bedrock exposes **Show Coordinates** in world settings.
