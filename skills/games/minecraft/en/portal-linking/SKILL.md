---
name: minecraft-portal-linking
title: "Nether portal search and scale"
description: "Convert horizontal coordinates and compare competing portal destinations."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Nether Portal", "Coordinates", "Travel", "8:1"]
sources:
  - title: "Minecraft Wiki · Nether Portal"
    url: "https://minecraft.wiki/w/Nether_Portal"
  - title: "Minecraft Wiki · Coordinates"
    url: "https://minecraft.wiki/w/Coordinates"
---

# Nether portal search and scale

Record the active portal’s interior coordinates using `F3` in Java. Use the purple portal blocks as reference points rather than the outside frame.

- From Overworld to Nether divide **X and Z by 8**. Multiply both by 8 on the return trip. Keep the signs. Y stays on a 1:1 scale.

- An Overworld location `800 70 −240` corresponds to `100 70 −30` in the Nether. A different safe Y is possible but affects which portal is nearest.

![Overworld · ÷8 · 800   70   −240 · Nether · ×8 · 100   70   −30](./assets/portal-linking.svg)

- Java searches the destination dimension around the converted point. The horizontal square extends 16 blocks each way in the Nether or 128 in the Overworld.

- The closest eligible active portal wins by three-dimensional distance. Without a candidate the game attempts to generate a new portal at a suitable location.

- Each trip searches afresh. For an unexpected return, compare both converted destinations, including height, against nearby active portals.
