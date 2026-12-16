---
name: minecraft-locator-bar
title: "Locator Bar and player markers"
description: "Read direction and height cues where the experience bar normally appears."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Locator Bar", "Heads-up display", "Game rule", "Player markers"]
sources:
  - title: "Minecraft Wiki · Locator Bar"
    url: "https://minecraft.wiki/w/Locator_Bar"
  - title: "Minecraft Wiki · Heads-up display"
    url: "https://minecraft.wiki/w/Heads-up_display"
  - title: "Minecraft Wiki · Game rule"
    url: "https://minecraft.wiki/w/Game_rule"
---

# Locator Bar and player markers

In Java 1.21.8 multiplayer, the **Locator Bar** can replace the experience progress bar above the hotbar when other players are tracked.

- Each colored marker indicates a player’s bearing. Turn until the desired marker reaches the middle to face that direction.

- A small arrow above or below a marker indicates a player significantly above or below you. The marker gives a direction without a precise Y coordinate.

![Markers show direction on the bar and arrows indicate elevation](./assets/locator-bar.svg)

- Markers change shape with distance. They indicate approximate range. Use shared coordinates for a specific block location.

- Gaining experience temporarily brings back the experience bar. The player’s accumulated experience remains available while the locator is visible.

- With command permission, query `/gamerule locatorBar`. Set it to `false` to disable the feature for the world or `true` to restore it in this version.
