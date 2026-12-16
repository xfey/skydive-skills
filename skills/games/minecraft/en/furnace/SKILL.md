---
name: minecraft-furnace
title: "Furnace slots and fuel budget"
description: "Match burn time to batches and route automated input and output."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Furnace", "Smelting", "Hopper", "Fuel"]
sources:
  - title: "Minecraft Wiki · Furnace"
    url: "https://minecraft.wiki/w/Furnace"
  - title: "Minecraft Wiki · Smelting"
    url: "https://minecraft.wiki/w/Smelting"
  - title: "Minecraft Wiki · Hopper"
    url: "https://minecraft.wiki/w/Hopper"
---

# Furnace slots and fuel budget

Use the furnace. Put smeltable material above the flame and fuel below. The **flame** tracks fuel left and the **arrow** tracks the current item.

- Most standard recipes take 200 game ticks, or 10 seconds. One coal or charcoal burns for 1,600 ticks, enough for eight uninterrupted operations.

- For 17 standard inputs, three coal cover the batch. Burning continues while the output is blocked or input is empty, wasting unused time.

![Material above, fuel from the side, extraction below](./assets/furnace.svg)

- An incompatible result or full stack blocks the next operation. Remove the output or match the next recipe’s result to the existing stack.

- Point a hopper into the top for material and one into a side for fuel. A hopper directly underneath pulls results and can remove empty buckets.

- Java stores recipe experience when hoppers remove output. Take a later result manually to collect the accumulated experience.
