---
name: minecraft-structure-save
title: "Structure bounds and saving"
description: "Set a relative origin, measure an inclusive box and save a named structure."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Structure Block", "Structure file format", "Commands", "Corner"]
sources:
  - title: "Minecraft Wiki · Structure Block"
    url: "https://minecraft.wiki/w/Structure_Block"
  - title: "Minecraft Wiki · Structure file format"
    url: "https://minecraft.wiki/w/Structure_file_format"
---

# Structure bounds and saving

In Creative with operator permission use `/give @s minecraft:structure_block`. Open the block and cycle the mode button to **Save**.

- Enter a lowercase ID such as `demo:room`. **Relative Position** offsets the minimum corner from the structure block along X, Y and Z.

- **Structure Size** is a count, up to 48 per axis in Java. Offset `1 0 1` and size `5 3 5` include local X and Z from 1 through 5, Y from 0 through 2.

![Offset · 1   0   1 · Size · 5   3   5 · Last block · 5   2   5](./assets/structure-save.svg)

- For automatic bounds, place two **Corner** blocks diagonally outside opposite corners using the same ID. Choose **DETECT** in Save mode to measure the space between them.

- Inspect the outline and toggle **Include Entities** for entities such as item frames. Structure voids preserve destination blocks during loading, while saved air can clear them.

- Click **SAVE** to write the structure file. **Done** stores the block settings. Keep the save block outside the selection unless it belongs in the structure.
