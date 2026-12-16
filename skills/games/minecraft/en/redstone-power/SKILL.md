---
name: minecraft-redstone-power
title: "Dust strength and block power"
description: "Trace signal decay and distinguish strong and weak block power."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Redstone circuits", "Redstone Dust", "Redstone", "Strong power"]
sources:
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
  - title: "Minecraft Wiki · Redstone Dust"
    url: "https://minecraft.wiki/w/Redstone_Dust"
---

# Dust strength and block power

Place redstone dust on a supported surface to form wire. **0** means off and **15** is full strength. A lever can supply 15 to adjacent dust.

- Each additional dust segment loses one point. Starting with 15 at the first dust, the fifteenth has 1 and the sixteenth is off.

- Aim at dust with `F3` open in Java to read its `power` property. Right-click isolated dust to toggle dot and cross shapes and change horizontal connections.

![Dust segments 1 through 16 carry strengths 15 down to 0](./assets/redstone-power.svg)

- A repeater facing into a conducting block **strongly powers** it. That block can drive adjacent dust as well as nearby mechanisms.

- Powered dust pointing into a conducting block **weakly powers** it. The block can activate an adjacent mechanism or repeater but cannot light another dust line directly.

- Charged blocks do not pass charge through an arbitrary row of solid blocks. Check the wire’s direction and whether each intermediate block conducts.
