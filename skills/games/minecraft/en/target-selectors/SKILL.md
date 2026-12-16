---
name: minecraft-target-selectors
title: "Selector scope and execution context"
description: "Filter players and entities while keeping executor and position distinct."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Target selectors", "Commands/execute", "Commands", "@s"]
sources:
  - title: "Minecraft Wiki · Target selectors"
    url: "https://minecraft.wiki/w/Target_selectors"
  - title: "Minecraft Wiki · Commands/execute"
    url: "https://minecraft.wiki/w/Commands/execute"
---

# Selector scope and execution context

In a Java command target argument, `@p` selects the nearest player to the execution position. `@a` selects all matching players.

- `@e` includes entities such as players, animals and dropped items. Limit the type with `@e[type=minecraft:item]` for dropped items only.

- `@s` means the executing entity. In player chat that is the player. A command block has no executing entity until a command supplies one.

![@p · Nearest player · @a · All players · @e · Entities · @s · Executor](./assets/target-selectors.svg)

- Use `@a[distance=..10]` for players within ten blocks, including the boundary. `distance=3..10` also excludes those closer than three.

- `@e[type=minecraft:cow,sort=nearest,limit=1]` picks one nearest cow. Specify ordering when limiting a normally unordered selection.

- `/execute as @a at @s run say hello` runs once as each player at that player’s position. `as` sets identity and `at` takes position, rotation and dimension.
