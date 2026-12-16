---
name: raycast-window-layouts
title: "Save multi-app layouts for each display setup"
description: "Capture visible windows or build a Pro layout with app targets, positions and launch arguments."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Create Layout", "Save Current Layout", "Other Windows", "Pro"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# Save multi-app layouts for each display setup

Capture visible windows or build a Pro layout with app targets, positions and launch arguments.

1. Arrange the windows and run **Save Current Layout** to open a populated draft. For a blank layout use **Create Layout** under **Window Management**.

2. In the right-hand **Windows** panel, assign each app to a display and set its size, position and offset. Each display accepts up to eight windows.

3. Use **+ → Add Visible Windows** to capture additional entries. The **Argument** menu accepts **Quicklink**, **File or Folder**, **URL** or **Command Line Arguments**.

![Laptop → Two windows · Display 1 → Main workspace · Display 2 → Stacked windows](./assets/diagram.svg)

4. Under **Other Windows**, choose **None** to leave unlisted windows alone. **Minimize Others** hides them in the Dock. **Close Others** requests closure and may prompt to save.

5. Save separately named layouts for laptop and docked display profiles. Invoke the matching name in Root Search or give each a hotkey in **Settings → Shortcuts**.

6. With Stage Manager, group the apps with `⇧` before applying the layout if only the top window stays visible.
