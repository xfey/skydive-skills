---
name: minecraft-anvil-order
title: "Anvil order and prior work"
description: "Compare merge directions and calculate the next prior work penalty."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Anvil mechanics", "Enchanted Book", "Gear", "Prior work penalty"]
sources:
  - title: "Minecraft Wiki · Anvil mechanics"
    url: "https://minecraft.wiki/w/Anvil_mechanics"
  - title: "Minecraft Wiki · Enchanted Book"
    url: "https://minecraft.wiki/w/Enchanted_Book"
---

# Anvil order and prior work

In the anvil, the **left** item survives and the **right** item supplies enchantments. Swap two books before committing to compare prices and results.

- Equal enchantment levels combine one level higher up to their cap. Unequal levels normally keep the higher one. Incompatible additions such as Fortune against Silk Touch can be rejected.

- Fresh items start at penalty 0. Each non-name-only operation sets the output penalty to `2 × max(left, right) + 1`.

![Four fresh inputs form two pairs at penalty 1, then one result at 3](./assets/anvil-order.svg)

- The current bill includes **both** input penalties plus work costs. Inputs with penalties 3 and 7 add 10 now and leave 15 on the result.

- Merging four fresh books as two pairs then one pair gives penalty 3. Appending three fresh books to the first in sequence leaves 7.

- Balanced pairs limit penalty growth. Expensive enchantments can cost extra when transferred repeatedly, so compare the output tooltip and each price against the 39-level Survival ceiling.
