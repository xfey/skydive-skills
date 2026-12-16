---
name: minecraft-chat-completion
title: "Chat command suggestions"
description: "Complete arguments, reuse command history and interpret syntax feedback."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Chat", "Commands", "Controls", "Tab"]
sources:
  - title: "Minecraft Wiki · Chat"
    url: "https://minecraft.wiki/w/Chat"
  - title: "Minecraft Wiki · Commands"
    url: "https://minecraft.wiki/w/Commands"
  - title: "Minecraft Wiki · Controls"
    url: "https://minecraft.wiki/w/Controls"
---

# Chat command suggestions

Press `T` to open chat or `/` to start with a slash. Java shows matching commands available to the current player.

- Type a prefix such as `/loc`. With the list visible use the arrow keys to highlight a candidate and `Tab` to insert it. `Shift+Tab` cycles backward.

- Add a space to inspect the next argument. In a usage hint, angle brackets mark a required argument and square brackets mark an optional one. Omit those brackets when typing values.

![Type · /loc · Tab · /locate · Space · Next argument](./assets/chat-completion.svg)

- Keep literal brackets required by selectors and item components. A red segment or error pointer indicates where parsing failed, sometimes just after an incomplete argument.

- `Enter` submits. `Esc` closes without sending. With suggestions dismissed, `↑` and `↓` recall entries. Use `⌘V` (`Ctrl+V` on Windows/Linux) to paste.

- `/help locate` shows the available syntax. Missing administrative commands can indicate insufficient permissions or a different server version.
