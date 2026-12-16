---
name: minecraft-armor-toughness
title: "Armor and toughness calculation"
description: "Interpret armor icons and calculate the reduction for a single hit."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Armor", "Damage", "Survival", "Armor Toughness"]
sources:
  - title: "Minecraft Wiki · Armor"
    url: "https://minecraft.wiki/w/Armor"
  - title: "Minecraft Wiki · Damage"
    url: "https://minecraft.wiki/w/Damage"
---

# Armor and toughness calculation

Open `E` and hover equipped armor to read **Armor** and **Armor Toughness**. Add each attribute across the four equipped pieces.

- Each full armor icon represents two armor points. The bar tops out visually at 20. Toughness has no separate HUD row.

- For ordinary armor-reducible damage in Java, let `A` be armor, `T` toughness and `D` incoming damage in points.

![A 20 · T 0 · 10 in → 4 taken · A 20 · T 8 · 10 in → 3 taken](./assets/armor-toughness.svg)

- Effective armor is `min(20, max(A ÷ 5, A − D ÷ (2 + T ÷ 4)))`. Each effective point stops 4% of that hit.

- At 20 armor, 8 toughness and 10 incoming points, effective armor is 17.5. The remaining 30% costs three health points before other reductions.

- Fall and drowning damage bypass ordinary armor. Protection enchantments and Resistance use separate rules. Bedrock uses a different armor calculation.
