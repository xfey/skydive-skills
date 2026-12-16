---
name: minecraft-repeater
title: "Repeater delay and side locking"
description: "Set one-way delay, restore signal strength and freeze the current output."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Redstone Repeater", "Redstone circuits", "Redstone", "Locking"]
sources:
  - title: "Minecraft Wiki · Redstone Repeater"
    url: "https://minecraft.wiki/w/Redstone_Repeater"
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
---

# Repeater delay and side locking

Place a **Redstone Repeater** with its arrow toward the destination. Feed the rear. The fixed front torch marks the output end.

- Any positive rear input becomes strength 15 at the front. The repeater prevents reverse flow and isolates adjacent parallel wires.

- Use the repeater to cycle 1, 2, 3 and 4 redstone ticks. One redstone tick is two game ticks, normally 0.1 seconds.

![1 tick · 0.1 s · 2 ticks · 0.2 s · 3 ticks · 0.3 s · 4 ticks · 0.4 s](./assets/repeater.svg)

- Delays add along a chain. Settings 4 and 2 produce a six-tick delay. A short on-pulse can be stretched to the repeater’s delay.

- Aim a powered repeater or comparator directly into a side. The crossbar indicates a lock that holds either an on or off state. Side dust alone cannot lock it.

- Remove side power to resume following the rear input. Keep the lock transition separate from the input edge when timing a latch.
