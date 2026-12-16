---
name: minecraft-command-blocks
title: "Command block modes and chains"
description: "Set activation, direction and success conditions for chained commands."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Command Block", "Commands/execute", "Commands", "Conditional"]
sources:
  - title: "Minecraft Wiki · Command Block"
    url: "https://minecraft.wiki/w/Command_Block"
  - title: "Minecraft Wiki · Commands/execute"
    url: "https://minecraft.wiki/w/Commands/execute"
---

# Command block modes and chains

As an operator in Creative, run `/give @s minecraft:command_block`, place the block and right-click it. Dedicated Java 1.21.8 servers must enable command blocks.

- Enter one **Console Command** such as `time query daytime`. The leading slash is optional. Relative positions start at the block, and `@s` needs an entity executor.

- **Impulse** runs once on activation. **Repeat** runs every game tick while active. **Chain** runs when reached by a preceding command block.

![Impulse · Needs Redstone · Chain · Always Active · Chain · Conditional](./assets/command-blocks.svg)

- **Needs Redstone** requires power. **Always Active** removes that requirement. An always-active chain still waits for the chain trigger.

- Point each arrow into the next block. **Conditional** checks whether the block directly behind succeeded. At bends this can differ from the block that triggered it.

- Choose **Done** to store changes. Reopen after activation and inspect **Previous Output** with output tracking enabled. A comparator can read the success count up to 15.
