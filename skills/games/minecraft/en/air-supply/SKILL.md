---
name: minecraft-air-supply
title: "Air bubbles and recovery"
description: "Time submersion and distinguish air recovery from extended breathing."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Drowning", "Respiration", "Water Breathing", "Oxygen"]
sources:
  - title: "Minecraft Wiki · Drowning"
    url: "https://minecraft.wiki/w/Drowning"
  - title: "Minecraft Wiki · Respiration"
    url: "https://minecraft.wiki/w/Respiration"
  - title: "Minecraft Wiki · Water Breathing"
    url: "https://minecraft.wiki/w/Water_Breathing"
---

# Air bubbles and recovery

Watch the bubbles above the food bar when your eyes go underwater. A normal full meter holds **300 ticks**, about 15 seconds at 20 ticks per second.

- Once air runs out, continued submersion normally costs two health points per second. Armor points alone do not reduce drowning.

- Raise the eyes into breathable air. Java restores four air units per tick, so allow about 3.75 seconds to refill from zero.

![300 · Full air · 0 · 15 s submerged · +4 per tick · Surface recovery](./assets/air-supply.svg)

- The **Respiration** helmet enchantment randomly skips air loss. Each level adds roughly 15 seconds on average, so the last bubble is a better guide than a fixed timer.

- The **Water Breathing** effect prevents normal underwater air depletion. Check its duration in `E`. **Aqua Affinity** affects mining speed instead.

- A bubble column replenishes air. Soul sand carries entities upward and magma blocks pull them downward, so watch the direction of travel.
