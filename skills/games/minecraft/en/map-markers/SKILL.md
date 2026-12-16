---
name: minecraft-map-markers
title: "Map scale and banner markers"
description: "Read map coverage and place named Java waypoints."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Map", "Banner", "Travel", "Scale"]
sources:
  - title: "Minecraft Wiki · Map"
    url: "https://minecraft.wiki/w/Map"
  - title: "Minecraft Wiki · Banner"
    url: "https://minecraft.wiki/w/Banner"
---

# Map scale and banner markers

Use an empty map to initialize it. The top is north. The pointer shows position and facing in the Overworld, and becomes an edge marker outside the area.

- All standard maps have 128×128 pixels. At scale level `n` each pixel spans `2ⁿ` blocks on each axis. Level 0 covers 128 blocks per side.

- Map centers snap to a grid at each scale. To start an adjacent sheet, move beyond the current area before activating another map of the same scale.

![Level 0 · 128 · Level 1 · 256 · Level 2 · 512 · Level 3 · 1,024 · Level 4 · 2,048](./assets/map-markers.svg)

- In Java, rename a banner on an anvil and place it within coverage. Use the held map on the banner to add a marker in its base color with the custom name.

- Use the same map on that banner again to remove the marker. Copies sharing the same map ID show the same updates.

- Bedrock lacks Java’s banner toggle. A Bedrock locator map includes player markers, while an ordinary empty map made without a compass can omit them.
