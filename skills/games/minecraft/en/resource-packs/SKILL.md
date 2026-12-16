---
name: minecraft-resource-packs
title: "Resource pack priority"
description: "Load local assets, resolve file conflicts and reload the client."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Resource pack", "Options", "Worlds", "F3+T"]
sources:
  - title: "Minecraft Wiki · Resource pack"
    url: "https://minecraft.wiki/w/Resource_pack"
  - title: "Minecraft Wiki · Options"
    url: "https://minecraft.wiki/w/Options"
---

# Resource pack priority

Open **Options → Resource Packs → Open Pack Folder**. Use a folder or ZIP with `pack.mcmeta` at its root and content under `assets`.

- Drag a pack onto the selection screen to copy it. A second outer folder that hides the metadata can keep a pack off the list.

- Hover over the icon under **Available** and click the right arrow. Under **Selected**, use up and down arrows to change priority.

![Top pack · Overrides matching textures · Lower pack · Supplies missing textures · Default · Built-in assets](./assets/resource-packs.svg)

- For two textures at the same namespace and path, the upper pack wins. A missing texture can come from a lower pack or the built-in assets.

- **Done** applies the stack. In a world, `F3+T` reloads client resources after local edits. Add `Fn` on Macs using media keys.

- An incompatibility label refers to pack format. Check the target release if models or fonts fail. Server recipes belong in a world data pack.
