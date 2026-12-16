---
name: raycast-spotlight-key
title: "Give Raycast the Spotlight shortcut"
description: "Open Raycast with ⌘Space while keeping Spotlight indexing available for file contents."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Raycast Hotkey", "Spotlight", "⌘Space", "Pop to Root Search"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Keyboard Shortcuts · Raycast Manual"
    url: "https://manual.raycast.com/keyboard-shortcuts"
---

# Give Raycast the Spotlight shortcut

Open Raycast with ⌘Space while keeping Spotlight indexing available for file contents.

1. Open Raycast from its menu bar icon or try `⌥Space`. Press `⌘,` for **Settings**.

2. In macOS **System Settings → Keyboard → Keyboard Shortcuts → Spotlight**, clear or reassign **Show Spotlight search**.

3. In Raycast **Settings → General**, click **Raycast Hotkey** and press `⌘Space` once to record it.

![Show Spotlight search → Release ⌘Space · General → Record ⌘Space · Pop to Root Search → Immediately](./assets/diagram.svg)

4. Tap the new shortcut from another app to show or dismiss the launcher. If it feels delayed, check whether Siri uses the same long press.

5. If the input language changes instead, inspect **Keyboard Shortcuts → Input Sources** for another binding.

6. Use **Settings → Launcher → Pop to Root Search** to reopen at the root **Immediately** or retain the last view for up to 180 seconds.
