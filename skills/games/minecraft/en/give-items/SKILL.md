---
name: minecraft-give-items
title: "Give counts and item components"
description: "Specify an item ID, quantity and component values in Java syntax."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Commands/give", "Data component format", "Commands", "/give"]
sources:
  - title: "Minecraft Wiki · Commands/give"
    url: "https://minecraft.wiki/w/Commands/give"
  - title: "Minecraft Wiki · Data component format"
    url: "https://minecraft.wiki/w/Data_component_format"
---

# Give counts and item components

With permission open chat and type `/give @s minecraft:stone 32`. Arguments are recipients, item and optional positive count. The default count is one.

- `@s` targets the player typing the command. `@a` gives the specified count to each player. A command block can use `@p` to select its nearest player.

- Use `Tab` to complete IDs. In Java, `F3+H` enables advanced tooltips so a hovered inventory item shows its namespaced ID. On Mac add `Fn` if needed.

![Recipient · @s · Item · minecraft:stone · Count · 32](./assets/give-items.svg)

- Java 1.21.8 components go in square brackets directly after the ID. `/give @s minecraft:diamond_pickaxe[minecraft:damage=10] 1` supplies a tool missing ten durability points.

- Separate multiple component assignments with commas. The count follows a space after the closing bracket. Different components can prevent otherwise identical items stacking.

- Excess items that do not fit can drop at the recipient’s feet. Bedrock uses a different argument format for item data.
