---
name: raycast-displays-spaces
title: "Move windows across displays and Spaces"
description: "Target a physical screen or a macOS desktop while controlling which window has focus."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Window Management", "Move to Next Display", "Move to Next Space"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Navigation · Raycast Manual"
    url: "https://manual.raycast.com/navigation"
---

# Move windows across displays and Spaces

Target a physical screen or a macOS desktop while controlling which window has focus.

1. Use **Switch Windows** to focus the intended document. Leave native fullscreen before moving or resizing it.

2. Run **Move to Next Display** or **Move to Previous Display** for another monitor. Follow with **Left Half** on the destination.

3. Raycast calculates fractions on the window’s current display. On mixed-resolution screens, move first so the new display determines the size.

![Move to Next Display → Window changes screen · Move to Next Space → Window changes desktop · Switch to Next Space → Only the view changes](./assets/diagram.svg)

4. For another virtual desktop run **Move to Next Space** or **Move to Previous Space** on the window.

5. Use **Switch to Next Space** or **Switch to Previous Space** to change the active desktop while leaving the window behind.

6. **Minimize on This Display** targets every window on the display where Raycast opens. Check **Settings → Launcher → Show Raycast on** before using it.
