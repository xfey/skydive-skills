---
name: minecraft-container-signals
title: "Comparator fullness calculation"
description: "Convert mixed stack sizes to signal values and identify special readers."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Redstone Comparator", "Hopper", "Redstone", "Container fullness"]
sources:
  - title: "Minecraft Wiki · Redstone Comparator"
    url: "https://minecraft.wiki/w/Redstone_Comparator"
  - title: "Minecraft Wiki · Hopper"
    url: "https://minecraft.wiki/w/Hopper"
---

# Comparator fullness calculation

Place the comparator’s **rear** against the container with side inputs off. Read the first output dust. An empty ordinary container outputs 0.

- For each slot divide count by that item’s stack limit. A tool, 16 eggs or 64 stone each fill one slot completely. Empty slots count as zero.

- Average these fractions across **all** slots. For nonempty ordinary containers the signal is `1 + floor(14 × average)`.

![Empty · 0 · 1 of 5 full · 3 · Half full · 8 · All full · 15](./assets/container-signals.svg)

- One full slot in a five-slot hopper gives `1 + floor(14 ÷ 5) = 3`. With only 64-stack items, 22 items give 1 and 23 give 2.

- A double chest averages across 54 slots. Both halves share the reading. A single nonstackable item contributes a whole slot.

- Special blocks have different rules. A crafter counts disabled and occupied slots, and a composter reports its fill stage.
