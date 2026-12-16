---
name: minecraft-comparator-modes
title: "Comparator compare and subtract"
description: "Calculate output from the rear signal and the stronger side input."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Redstone Comparator", "Redstone circuits", "Redstone", "Subtract"]
sources:
  - title: "Minecraft Wiki · Redstone Comparator"
    url: "https://minecraft.wiki/w/Redstone_Comparator"
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
---

# Comparator compare and subtract

Place the **Redstone Comparator** with two torches at the rear and one at the front. Use it to switch the front torch between dim and lit.

- Let `R` be rear strength and `S` the larger of the two side strengths. Side inputs of 3 and 6 give `S = 6`.

- In **compare** mode the front torch is down and dim. Output is `R` when `R ≥ S`, otherwise zero. A tie passes the rear signal.

![Compare · R ≥ S · 9 and 6 → 9 · Subtract · R − S · 9 and 6 → 3](./assets/comparator-modes.svg)

- In **subtract** mode the front torch is raised and lit. Output is `max(R − S, 0)`. A tie now produces zero.

- With no side signal, either mode carries the rear value without boosting it. A comparator normally responds after one redstone tick.

- Measure on the first dust in front. Extra dust loses strength, and a repeater before the measurement would convert any positive value to 15.
