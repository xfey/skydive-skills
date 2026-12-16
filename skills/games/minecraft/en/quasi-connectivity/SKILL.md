---
name: minecraft-quasi-connectivity
title: "Quasi-connectivity and updates"
description: "Diagnose a Java piston that changes state only after a neighboring update."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Quasi-connectivity", "Piston", "Redstone", "Block update"]
sources:
  - title: "Minecraft Wiki · Quasi-connectivity"
    url: "https://minecraft.wiki/w/Quasi-connectivity"
  - title: "Minecraft Wiki · Piston"
    url: "https://minecraft.wiki/w/Piston"
---

# Quasi-connectivity and updates

A Java piston can activate when the space **one block above its base** would receive activation power, even when that space is air.

- Test the geometry with a redstone block two blocks above the base and air between them. The upper space is adjacent to power while the base is not.

- The piston still needs an update to evaluate its state. Placing or removing a block beside the base can supply that update.

![Y + 2 · Redstone block · Y + 1 · Air next to power · Y · Piston · needs update](./assets/quasi-connectivity.svg)

- Removing the distant power can likewise leave the piston extended until another update arrives. Check above and diagonally above when a piston appears stuck.

- This rule also applies to Java droppers and dispensers. It does not give every redstone component a second activation position.

- Bedrock lacks Java’s quasi-connectivity. For a direct input, aim a repeater at the base so the signal change also updates it.
