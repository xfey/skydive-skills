---
name: minecraft-anvil-costs
title: "Anvil repairs, names and level cap"
description: "Read the preview cost, choose repair inputs and handle the 40-level limit."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Anvil", "Anvil mechanics", "Gear", "Too Expensive!"]
sources:
  - title: "Minecraft Wiki · Anvil"
    url: "https://minecraft.wiki/w/Anvil"
  - title: "Minecraft Wiki · Anvil mechanics"
    url: "https://minecraft.wiki/w/Anvil_mechanics"
---

# Anvil repairs, names and level cap

Open **Repair & Name** at an anvil. Put the target on the left and a compatible material, same item type or enchanted book on the right.

- Each accepted repair material restores up to one quarter of maximum durability. The anvil spends only the units needed for the preview.

- Two matching damaged items combine remaining durability plus a 12% maximum-durability bonus, capped at full. Inspect the resulting enchantments as well.

![Left · Target · Right · Material or book · Output · Pay levels](./assets/anvil-costs.svg)

- Edit the upper text field to rename. Clear a custom name to restore the default. A name change adds one level and can accompany another operation.

- Taking the output spends the levels shown in green. A red numeric cost means insufficient levels. **Too Expensive!** normally blocks Survival operations costing 40 or more.

- Rename-only work keeps the prior work penalty and caps the charge at 39. Creative bypasses the normal cost limit.
