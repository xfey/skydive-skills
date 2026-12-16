---
name: raycast-resize-restore
title: "Center, maximize and restore window bounds"
description: "Choose which dimensions change and recover the previous position after resizing."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Window Management", "Center", "Reasonable Size", "Restore"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
---

# Center, maximize and restore window bounds

Choose which dimensions change and recover the previous position after resizing.

1. Run **Center** on the focused window to move it to the middle while preserving width and height.

2. **Reasonable Size** resizes to 60% of the screen, capped at 1025 × 900 px. Run **Center** afterwards if placement matters.

3. Choose **Maximize Height** to retain the width or **Maximize Width** to retain the height.

![Center → Same dimensions · Maximize Height → Keep the width · Maximize → Fill desktop](./assets/diagram.svg)

4. **Maximize** fills the available desktop. **Toggle Fullscreen** enters or exits the app’s native full-screen mode.

5. For an exact frame use **Resize Window** with **Width** and **Height**. **Move Window** accepts coordinates such as `100,100`.

6. Run **Restore** to return to the previous size and position. Bind it under **Settings → Window Management** for quick reversals.
