---
name: minecraft-command-coordinates
title: "Absolute, relative and local axes"
description: "Choose a fixed location, world-axis offset or view-relative displacement."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Coordinates", "Commands/execute", "Commands", "Local coordinates"]
sources:
  - title: "Minecraft Wiki · Coordinates"
    url: "https://minecraft.wiki/w/Coordinates"
  - title: "Minecraft Wiki · Commands/execute"
    url: "https://minecraft.wiki/w/Commands/execute"
---

# Absolute, relative and local axes

In position arguments, three plain coordinates give **X Y Z** in the execution dimension. East, up and south are the positive directions.

- `~` uses the current execution coordinate on that axis. `~3 ~ ~-2` adds three east, keeps height and moves two north regardless of facing.

- Mix plain and relative axes to pin one value. `~ 80 ~` fixes Y at 80 and preserves X and Z. The origin for a command block is its center.

![X Y Z · World position · ~ ~ ~ · World offsets · ^ ^ ^ · Left · up · forward](./assets/command-coordinates.svg)

- Local coordinates use `^left ^up ^forward`. `^ ^ ^5` is five blocks forward along the viewing direction, including pitch. A negative first value goes right.

- All three must use carets together. A bare caret means zero. Use `/execute rotated ~ 0 run tp @s ^ ^ ^2` for horizontal forward movement in player chat.

- Positions normally start at the feet for a player. `execute anchored eyes` changes the anchor for local coordinates. A target selector alone does not move the command origin.
