---
name: raycast-half-cycle
title: "Tile halves and cycle window widths"
description: "Bind left and right placement to Hyper shortcuts and decide what repeated presses do."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Window Management", "Left Half", "Right Half", "Hyper Key"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Hyper Key · Raycast Manual"
    url: "https://manual.raycast.com/hyper-key"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# Tile halves and cycle window widths

Bind left and right placement to Hyper shortcuts and decide what repeated presses do.

1. Focus a resizable window and run **Left Half** or **Right Half**. Use **Top Half** and **Bottom Half** for a vertical stack.

2. Allow Raycast under **System Settings → Privacy & Security → Accessibility**. Exit native fullscreen if the window ignores resizing.

3. In **Settings → Window Management**, set the repeat behavior for **Left Half** and **Right Half** to cycle sizes or move across displays.

![Left Half → Left 50% · Right Half → Right 50% · Top Half → Upper 50%](./assets/diagram.svg)

4. For a four-modifier shortcut set **Settings → Keyboard → Hyper Key** to **Caps Lock** and enable **Include Shift** for `⌃⌥⇧⌘`.

5. On each command use `⌘K → Configure Command → Set Hotkey`. Try `✦H` for left and `✦L` for right, or apply a familiar shortcut set under **Presets**.

6. Repeat a binding on the same focused window to cycle. For a specific fraction in one press, bind **First Third** or **Last Two Thirds** directly.
