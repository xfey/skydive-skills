---
name: minecraft-locate-teleport
title: "Locate results and teleport targets"
description: "Interpret returned coordinates and choose an explicit teleport destination."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Commands/locate", "Commands/teleport", "Commands", "/tp"]
sources:
  - title: "Minecraft Wiki · Commands/locate"
    url: "https://minecraft.wiki/w/Commands/locate"
  - title: "Minecraft Wiki · Commands/teleport"
    url: "https://minecraft.wiki/w/Commands/teleport"
---

# Locate results and teleport targets

With command permission type `/locate`, a space and `Tab`. Java offers `structure`, `biome` and `poi` for structures, biomes and points of interest.

- `/locate structure minecraft:village_plains` searches from the execution position in its dimension. `/locate biome minecraft:cherry_grove` finds a matching biome.

- Read X, Y and Z in chat. Some results show `~` instead of a surveyed height. Click the coordinates to suggest a teleport command in the input field.

![Locate · X · ~ · Z · Inspect · Choose Y · Teleport · Confirm target](./assets/locate-teleport.svg)

- `/tp @s 120 80 -45` moves the executing player to coordinates. Replace all values with the intended destination. A relative Y preserves current elevation and can land inside terrain.

- `/tp @s Alex` moves you to a player named Alex. `/tp Alex @s` reverses who moves. The destination entity must resolve to a single entity.

- For another dimension use `/execute in minecraft:the_nether run locate structure minecraft:fortress`. Use the same dimension context for a coordinate teleport there.
