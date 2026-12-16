---
name: raycast-quit-apps
title: "Hide apps, quit in bulk or end one process"
description: "Keep chosen apps running and distinguish a normal quit from forced termination."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["System Actions", "Quit All Apps", "Kill Process", "Force Quit Application"]
sources:
  - title: "System Commands · Raycast Manual"
    url: "https://manual.raycast.com/system-commands"
  - title: "Applications · Raycast Manual"
    url: "https://manual.raycast.com/applications"
  - title: "Kill Process · Raycast Store"
    url: "https://www.raycast.com/rolandleth/kill-process"
  - title: "System · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/system"
---

# Hide apps, quit in bulk or end one process

Keep chosen apps running and distinguish a normal quit from forced termination.

1. Run **Hide All Apps Except Frontmost** to clear other windows while their apps continue running.

2. To close apps, use **Quit All Apps** in v2 or **Quit All Applications** in v1. **Quit All Apps Except Frontmost** keeps the active app open.

3. Press `⌘,`, search Settings for **Quit All Apps**, then add exceptions in **Excluded Applications**. **Show Warning Before Quitting Applications** applies to both bulk commands.

![Hide → Keep apps running · Quit All Apps → Respect exclusions · Kill Process → Store extension](./assets/diagram.svg)

4. For just one app, select it in Root Search and press `⌃⇧Q` for **Quit Application** or `⌘R` for **Restart Application**.
5. Reserve **Force Quit Application** (`⌃⌥⇧Q`) for an unresponsive app. Unsaved work can be lost.

6. For a background process, install **Kill Process** by `rolandleth` from **Store**. Run it, filter by process name, check CPU or memory usage and press `⌘K` to review the available actions before ending it.
