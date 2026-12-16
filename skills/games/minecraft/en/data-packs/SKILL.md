---
name: minecraft-data-packs
title: "Data pack selection and reload"
description: "Enable world data, inspect pack order and refresh functions or recipes."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Data pack", "Commands/datapack", "Commands/reload", "/reload"]
sources:
  - title: "Minecraft Wiki · Data pack"
    url: "https://minecraft.wiki/w/Data_pack"
  - title: "Minecraft Wiki · Commands/datapack"
    url: "https://minecraft.wiki/w/Commands/datapack"
  - title: "Minecraft Wiki · Commands/reload"
    url: "https://minecraft.wiki/w/Commands/reload"
---

# Data pack selection and reload

In **Create New World → More → Data Packs**, drag in a ZIP or folder. Move its icon from **Available** to **Selected**, then choose **Done**.

- Place `pack.mcmeta` and `data` together at the root. Java 1.21.8 uses singular directories such as `data/example/function` and `data/example/recipe`.

- For an existing local save, use **Singleplayer → Edit → Open World Folder → datapacks**. The server owns these files in multiplayer.

![World folder · datapacks · Pack root · pack.mcmeta + data · Refresh · /reload](./assets/data-packs.svg)

- With command permission, run `/reload` and inspect `/datapack list enabled` or `/datapack list available`. Use `Tab` to complete quoted pack names.

- `/datapack enable "file/example" last` loads a folder pack last, giving its matching recipes priority. Substitute the actual suggested ID.

- `/datapack disable` takes a pack ID. Reload updates functions and recipes. World generation changes can require reopening or creating a world and leave existing chunks intact.
