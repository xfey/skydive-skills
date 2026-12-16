---
name: raycast-aliases-hotkeys
title: "Assign aliases and global hotkeys"
description: "Use a short search prefix for occasional commands and a direct shortcut for frequent ones."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Configure Command", "Set Alias", "Set Hotkey", "Shortcuts"]
sources:
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# Assign aliases and global hotkeys

Use a short search prefix for occasional commands and a direct shortcut for frequent ones.

1. Select a command in **Root Search** and press `⌘K → Configure Command → Set Alias`. Type `cb` for **Clipboard History** and save with `↩`.

2. An exact alias ranks first. Typing only its first few letters still moves it up the list. Aliases are saved in lowercase and match from the start.

3. For a command that takes arguments, type its alias then `Space` to focus the first input. A plain action like `cb` runs with `↩`.

![cb + ↩ → Open Clipboard History · Alias + Space → Focus first argument · Set Hotkey → Run from another app](./assets/diagram.svg)

4. Use `←` or `→` between argument fields and `Tab` between form fields. In plain Root Search, `Tab` can send the query to **Quick AI**.

5. Choose **Configure Command → Set Hotkey**, press a free combination and confirm with `↩`. The command now works while the launcher is hidden.

6. Both triggers can coexist. In **Settings → Shortcuts**, filter by **Alias Set** or **Hotkey Set** to edit existing bindings.
