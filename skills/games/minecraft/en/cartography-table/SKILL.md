---
name: minecraft-cartography-table
title: "Cartography table operations"
description: "Choose the lower input for scaling, copying or freezing map data."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Cartography Table", "Map", "Travel", "Locked map"]
sources:
  - title: "Minecraft Wiki · Cartography Table"
    url: "https://minecraft.wiki/w/Cartography_Table"
  - title: "Minecraft Wiki · Map"
    url: "https://minecraft.wiki/w/Map"
---

# Cartography table operations

Use the **Cartography Table**. Put an initialized map in the upper slot and choose one modifier for the lower slot.

- **Paper** increases the scale level by one, doubling the covered width and height. The maximum is level 4 with 2,048 blocks per side.

- Zooming out creates a new map area to explore. Existing detail needs to be surveyed again. The preview shows the change before you take it.

![Paper · Zoom out · Empty map · Two linked copies · Glass pane · Lock terrain](./assets/cartography-table.svg)

- An **Empty Map** yields two copies with the same ID. Exploring with either copy updates both, including one displayed in an item frame.

- A **Glass Pane** locks the map’s recorded terrain. Locked maps can be copied but can no longer be zoomed out or updated by exploration.

- Take the right-hand result to commit. Hover the map for scale and lock status. The lower slot takes one modifier per operation.
