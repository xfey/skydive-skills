---
name: raycast-deeplinks
title: "Launch commands from external deeplinks"
description: "Copy a command URL for Shortcuts, Obsidian or a browser and pass optional search text."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Copy Deeplink", "Shortcuts", "Obsidian", "raycast://"]
sources:
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
  - title: "Deeplinks · Raycast API"
    url: "https://developers.raycast.com/information/lifecycle/deeplinks"
  - title: "Deeplinks · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/deeplinks"
---

# Launch commands from external deeplinks

Copy a command URL for Shortcuts, Obsidian or a browser and pass optional search text.

1. Find an installed, enabled command in **Root Search**. Highlight the command itself, press `⌘K` and choose **Copy Deeplink**.

2. The form is `raycast://extensions/<owner>/<extension>/<command>`. Store identifiers come from the extension manifest and may differ from the display names.

3. For the built-in **My Schedule**, the address is `raycast://extensions/raycast/calendar/my-schedule`. Paste it in a browser address bar to invoke Raycast.

![raycast → Built-in owner · calendar → Extension identifier · my-schedule → Command identifier](./assets/diagram.svg)

4. In macOS Shortcuts, pass a **URL** action to **Open URLs**. In Obsidian use `[Schedule](raycast://extensions/raycast/calendar/my-schedule)`.

5. For a command with a search box append `?fallbackText=design%20notes` to prefill it. The `arguments` parameter takes a URL-encoded JSON object for commands with named inputs.

6. Confirm the requested command in Raycast. A copied link on another Mac requires the same command to be available and enabled there.
