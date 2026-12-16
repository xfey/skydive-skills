---
name: minecraft-world-saves
title: "Backups and re-creation"
description: "Distinguish a save archive from a new world based on the same seed."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["World", "Singleplayer", "Worlds", "Backup"]
sources:
  - title: "Minecraft Wiki · World"
    url: "https://minecraft.wiki/w/World"
  - title: "Minecraft Wiki · Singleplayer"
    url: "https://minecraft.wiki/w/Singleplayer"
---

# Backups and re-creation

Select a world in **Singleplayer → Edit**. **Make Backup** writes a ZIP of that world to the game directory’s backups folder.

- **Open Backups Folder** locates archives. **Open World Folder** goes to the active save containing `level.dat`, region data and player files.

- To restore separately, close the world and extract into a fresh folder under `saves`. Put `level.dat` directly inside that folder.

![Backup · Terrain + builds + players · Re-Create · Seed + settings](./assets/world-saves.svg)

- Reopen the world list. Two folders can show the same display name. Rename the restored copy in **Edit** to distinguish it.

- **Re-Create** opens the creation screen with settings from the selected save. Changes to blocks and player inventories stay in the original.

- **Optimize World** upgrades saved chunks to the current format. Back up first, especially before opening an older world in a newer release.
