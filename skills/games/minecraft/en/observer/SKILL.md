---
name: minecraft-observer
title: "Observer faces and pulse timing"
description: "Orient the sensing face and trace a two-tick Java output pulse."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Observer", "Redstone circuits", "Redstone", "Pulse"]
sources:
  - title: "Minecraft Wiki · Observer"
    url: "https://minecraft.wiki/w/Observer"
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
---

# Observer faces and pulse timing

Place an **Observer** with the face texture looking at the block to monitor. The red dot on the opposite end is the output.

- The observer watches only the immediately adjacent position in front of its face. The top arrow points toward the output.

- In Java a relevant block-state change, such as a crop growing or a lever toggling, schedules a pulse. Both on and off transitions can trigger it.

![Observer output is 15 from tick 2 to tick 4](./assets/observer.svg)

- After two game ticks the output rises to strength 15 for two game ticks, then falls to 0. This is a one-redstone-tick pulse.

- Rapid changes during a pending or active pulse can merge. Point the output into a repeater set to a longer delay to lengthen an isolated pulse.

- Container contents usually require a comparator. Bedrock observes a different set of updates, so Java pulse behavior can differ there.
