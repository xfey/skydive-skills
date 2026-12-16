---
name: obsidian-command-palette
title: "Command palette pins and slash commands"
description: "Run commands from the keyboard, keep favorites above recent actions and invoke them inline."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Command palette", "Pinned commands", "Slash commands"]
sources:
  - title: "Obsidian Help · Command palette"
    url: "https://help.obsidian.md/plugins/command-palette"
  - title: "Obsidian Help · Slash commands"
    url: "https://help.obsidian.md/plugins/slash-commands"
---

# Command palette pins and slash commands

The palette lists commands available in the current context. Its right column shows assigned hotkeys.

1. Enable **Command palette** under `Settings > Core plugins`. Press `⌘P` (`Ctrl+P`), type part of a command, select with ↑/↓ and press `Enter`.

2. Open `Settings > Command palette > Pinned commands`. Use **Select a command...** to pin a command. Click × beside a command to unpin it.

![Three ways to reach a command](./assets/command-palette.svg)

3. Since 1.8.3 the empty palette also promotes recent actions. Typing reranks matches, so a shorter command can overtake a recent one.

4. Enable **Slash commands** separately in `Core plugins`. Type `/` at line start or after whitespace, then filter and confirm. `Esc` or `Space` dismisses the suggestions.
