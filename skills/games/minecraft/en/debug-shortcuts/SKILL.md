---
name: minecraft-debug-shortcuts
title: "Chunk borders, hitboxes and reloads"
description: "Distinguish overlay toggles from client reloads and the mode switcher."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Debug screen", "Chunk", "Hitbox", "F3+G"]
sources:
  - title: "Minecraft Wiki · Debug screen"
    url: "https://minecraft.wiki/w/Debug_screen"
  - title: "Minecraft Wiki · Chunk"
    url: "https://minecraft.wiki/w/Chunk"
  - title: "Minecraft Wiki · Hitbox"
    url: "https://minecraft.wiki/w/Hitbox"
---

# Chunk borders, hitboxes and reloads

Hold `F3` and tap `Q` for Java’s shortcut list. Hold `Fn` too where macOS uses the top row for system controls.

- `F3+G` toggles chunk borders. Each chunk covers 16×16 blocks horizontally. Chunk X is `floor(block X ÷ 16)`, so block −1 belongs to chunk −1.

- `F3+B` toggles entity hitboxes. White outlines show bounds, a red plane marks eye height and a blue line indicates look direction where available.

![F3 + G · 16 × 16 borders · F3 + B · Entity bounds · F3 + A · Reload chunks](./assets/debug-shortcuts.svg)

- `F3+A` reloads client chunks to clear visual gaps. It preserves the saved terrain. `F3+T` reloads resource packs.

- `F3+H` toggles advanced tooltips. Hover an inventory item to see its identifier and, for damaged tools, numeric durability.

- With permission hold `F3`, tap `F4` to open the game mode switcher, repeat `F4` or point at a mode and release `F3` to apply. `F3+N` toggles Spectator and the previous mode.
