---
name: minecraft-hunger-saturation
title: "Hunger and saturation thresholds"
description: "Relate hidden saturation to sprinting, healing and starvation."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Hunger", "Food", "Survival", "Saturation"]
sources:
  - title: "Minecraft Wiki · Hunger"
    url: "https://minecraft.wiki/w/Hunger"
  - title: "Minecraft Wiki · Food"
    url: "https://minecraft.wiki/w/Food"
---

# Hunger and saturation thresholds

Ten full food icons mean **20 hunger points**. Hold Use with food selected to eat. Most foods require at least one missing point.

- Food also restores hidden saturation, capped at current hunger. Sprinting, jumping and healing build exhaustion.

- About four points of exhaustion drain one point of saturation. Once saturation runs out, the same activity drains one hunger point. A trembling food bar indicates depleted saturation.

![0 · Starvation · 6 · Sprint cutoff · 18 · Healing · 20 · Fast healing](./assets/hunger-saturation.svg)

- At 6 points or fewer, normal sprinting is unavailable. At 18 or more, natural regeneration normally restores one health point every four seconds.

- At 20 with saturation, Java checks for faster healing every half second. Each check heals up to one point and consumes food reserves through exhaustion.

- At zero, starvation costs one health point every four seconds down to 10 on Easy, 1 on Normal or 0 on Hard. Peaceful replenishes hunger.
