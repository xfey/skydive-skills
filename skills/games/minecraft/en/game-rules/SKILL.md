---
name: minecraft-game-rules
title: "Game rule queries and changes"
description: "Inspect current values and distinguish switches from numeric limits."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Game rule", "Commands/gamerule", "Commands", "keepInventory"]
sources:
  - title: "Minecraft Wiki · Game rule"
    url: "https://minecraft.wiki/w/Game_rule"
  - title: "Minecraft Wiki · Commands/gamerule"
    url: "https://minecraft.wiki/w/Commands/gamerule"
---

# Game rule queries and changes

Before creation open **More → Game Rules**. Hover a rule for details and use its toggle or number field. In an existing world use `/gamerule` with permission.

- In Java **1.21.8**, type `/gamerule keepInventory` with no final value to read the current setting. Add a space and use `Tab` to see accepted values.

- `/gamerule keepInventory true` keeps inventory and experience on death. Setting it to `false` changes future deaths. It cannot recover earlier drops.

![Boolean · keepInventory true · Integer · randomTickSpeed 3](./assets/game-rules.svg)

- `/gamerule doDaylightCycle false` freezes the daylight cycle at its current time. Set it back to `true` to resume the cycle.

- `/gamerule randomTickSpeed 3` restores Java’s default random block tick setting. It affects processes such as crop growth independently of the overall tick rate.

- Rules apply to the world across players. Newer Java releases use renamed identifiers such as `minecraft:keep_inventory`. Complete the rule name on the target server.
