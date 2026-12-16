---
name: minecraft-hopper-filter
title: "Hopper sorter threshold"
description: "Build a five-slot filter whose output rises from two to three."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Hopper", "Redstone Comparator", "Tutorials/Hopper", "Item sorter"]
sources:
  - title: "Minecraft Wiki · Hopper"
    url: "https://minecraft.wiki/w/Hopper"
  - title: "Minecraft Wiki · Redstone Comparator"
    url: "https://minecraft.wiki/w/Redstone_Comparator"
  - title: "Minecraft Wiki · Tutorials/Hopper"
    url: "https://minecraft.wiki/w/Tutorials/Hopper"
---

# Hopper sorter threshold

Run a supply hopper line above an enabled filter hopper. Aim the filter sideways into a non-container. Put an extraction hopper below it pointing to storage.

- For items stacking to 64, place **41 target items** in the first filter slot. Put one renamed 64-stack filler item in each remaining slot. Keep that filler out of the supply.

- Read the filter with a comparator. A total of 45 items gives strength 2. One matching arrival brings the total to 46 and strength to 3.

![41 matching items and four fillers give signal 2. The next match raises it to 3](./assets/hopper-filter.svg)

- Run three dust positions from the comparator. Only strength 3 reaches the third. Use a repeater there to power the support of a redstone torch that normally locks the extractor.

- At 46 the torch switches off, releasing the lower hopper to take one from slot one. At 45 the torch relights and locks it again. Keep torch power away from the filter.

- Even a full target slot plus four fillers totals 68, still strength 3. A different stack limit changes the threshold. The 41-item setting assumes 64 throughout.
