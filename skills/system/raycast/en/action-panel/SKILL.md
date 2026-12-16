---
name: raycast-action-panel
title: "Read the Action Panel and run secondary actions"
description: "Check what Return will do to the selected result before using a shortcut."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Action Panel", "Primary Action", "Secondary Action", "⌘K"]
sources:
  - title: "Action Panel · Raycast Manual"
    url: "https://manual.raycast.com/action-panel"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# Read the Action Panel and run secondary actions

Check what Return will do to the selected result before using a shortcut.

1. In **Root Search**, move with `↑` and `↓`. Jump between result sections with `⌘↑` and `⌘↓`.

2. Read the primary action in the footer. `↩` runs it. For a file this normally opens the file.

3. Press `⌘K` for the **Action Panel**. Type part of an action name, such as `path`, then press `↩` on **Copy Path**.

![↩ → Primary action · ⌘↩ → Secondary action in a list · ⌘K → Find actions for this result](./assets/diagram.svg)

4. Check the shortcuts beside the actions. Press `⌘K` again to close the panel while keeping the selection.

5. In a results list `⌘↩` runs the secondary action. In **Clipboard History** with paste primary, this copies the entry.

6. In a form, `⌘↩` submits the fields. Use `Esc` to step back or `⌘Esc` to return to Root Search.
