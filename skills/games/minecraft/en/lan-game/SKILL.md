---
name: minecraft-lan-game
title: "LAN hosting and permissions"
description: "Set the guest mode, port and command access for a shared session."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Multiplayer", "LAN world", "Worlds", "Open to LAN"]
sources:
  - title: "Minecraft Wiki · Multiplayer"
    url: "https://minecraft.wiki/w/Multiplayer"
  - title: "Minecraft Wiki · LAN world"
    url: "https://minecraft.wiki/w/LAN_world"
---

# LAN hosting and permissions

In a singleplayer world choose **Esc → Open to LAN**. The guest game mode controls how joining players enter the session.

- **Allow Commands** can enable commands for this session even if world creation left them off. Consider who can join before enabling it.

- Leave **Port Number** empty for automatic selection or enter a free port. **Start LAN World** prints the port in chat.

![Host · Open to LAN · Chat · Port number · Guest · Direct Connection](./assets/lan-game.svg)

- On another Java client on the same network, open **Multiplayer** and wait for the LAN entry. Match the host’s game version.

- If discovery fails, use **Direct Connection** with the host’s local address and announced port, for example `192.168.1.8:51234`.

- The pause menu leaves a shared world running. Saving and quitting ends hosting. Reopening alone restores the saved command setting.
