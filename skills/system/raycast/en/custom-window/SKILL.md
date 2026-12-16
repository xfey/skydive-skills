---
name: raycast-custom-window
title: "Build a custom Almost Maximize command"
description: "Use a centered percentage frame for equal margins or pin a fixed size with offsets."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Create Command", "Almost Maximize", "Offset", "Pro"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Window Management · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/window-management"
---

# Build a custom Almost Maximize command

Use a centered percentage frame for equal margins or pin a fixed size with offsets.

1. In **Settings → Window Management**, use **Create Command** for a custom Pro window command. Name it `Almost Maximize` to find it by that phrase.

2. Alternatively, highlight a fixed tile such as **Left Half** in Root Search and choose `⌘K → Duplicate Command` to prefill the form.

3. Pin to the center and set relative width and height to `90%`. With zero offsets the leftover 10% splits into 5% along each opposing edge.

![90% × 90% → Center anchor · Offset X = −5% → Shift left · Offset Y = +5% → Shift down](./assets/diagram.svg)

4. Use absolute points when both displays should keep the same numerical dimensions. Percentages resize with each display.

5. Set **Offset X** or **Y** between `−100%` and `+100%`. Negative values move left or up. Set margins in the frame because custom commands ignore window gaps.

6. Save, find the new name in Root Search and choose `⌘K → Configure Command → Set Hotkey`. **Restore** returns the focused window to its previous bounds.
