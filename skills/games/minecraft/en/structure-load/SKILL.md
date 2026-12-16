---
name: minecraft-structure-load
title: "Structure preview and transforms"
description: "Preview placement, adjust rotation and control partial placement."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Structure Block", "Structure Void", "Commands", "Structure Integrity"]
sources:
  - title: "Minecraft Wiki · Structure Block"
    url: "https://minecraft.wiki/w/Structure_Block"
  - title: "Minecraft Wiki · Structure Void"
    url: "https://minecraft.wiki/w/Structure_Void"
---

# Structure preview and transforms

Open a structure block as a Creative operator and cycle to **Load**. Enter the exact saved namespace and path, such as `demo:room`.

- Set **Relative Position** from this load block to the placement origin. Enable **Show Bounding Box** to see the intended extent.

- Press **LOAD**. If the saved size differs from the block’s cached size, Java prepares the outline first. When sizes already match it can place immediately.

![Load ID · demo:room · Transform · Mirror + rotation · Integrity · 1.0 = full](./assets/structure-load.svg)

- Reopen to adjust mirror and rotation in 90° steps. Transformations pivot around the placement origin, so the box can extend into negative axes.

- **Structure Integrity** of 1 places all eligible blocks. Lower values randomly omit blocks. A fixed nonzero seed makes a partial placement repeatable.

- Set **Include Entities** as needed, then click **LOAD** with the prepared size to place. Repeated loads can duplicate saved entities and overwrite existing blocks.
