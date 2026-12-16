---
name: minecraft-crafter
title: "Crafter slots and pulses"
description: "Reserve empty recipe cells and trigger one automated craft per pulse."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Crafter", "Redstone Comparator", "Crafting", "Disabled slots"]
sources:
  - title: "Minecraft Wiki · Crafter"
    url: "https://minecraft.wiki/w/Crafter"
  - title: "Minecraft Wiki · Redstone Comparator"
    url: "https://minecraft.wiki/w/Redstone_Comparator"
---

# Crafter slots and pulses

Open a **Crafter** and click an empty grid slot with an empty cursor to disable it. Click again to re-enable it.

- Disable every space that must stay empty. For sticks, leave two vertically adjacent slots open for planks. The right slot previews the result.

- Hoppers skip disabled slots. They fill empty enabled slots in reading order, then favor smaller compatible stacks. Mixed ingredients need controlled input order.

![Two vertical planks and seven disabled slots produce four sticks](./assets/crafter.svg)

- A comparator reads one point per occupied or disabled slot. With seven disabled and two filled it reads 9, even if the ingredients form no recipe.

- A rising redstone edge schedules one craft four game ticks later. Withdraw power before the next trigger. Continuous power produces no further batches.

- Face the front opening toward a container to insert the result and any remainders. With open space in front they eject into the world.
