---
name: gimp-performance-dashboard
title: "Dashboard cache, swap and performance logs"
description: "Relate rendering delays to tile cache pressure and disk-backed swap activity."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Dashboard", "Tile cache", "Swap", "Performance log", "Workspace"]
sources:
  - title: "GIMP 3.0 — Dashboard"
    url: "https://docs.gimp.org/3.0/en/gimp-dashboard-dialog.html"
  - title: "GIMP 3.0 — System Resources"
    url: "https://docs.gimp.org/3.0/en/gimp-prefs-system-resources.html"
---

# Dashboard cache, swap and performance logs

The Dashboard charts GIMP resources over time. CPU activity and swapping suggest different performance limits.

`Windows > Dockable Dialogs > Dashboard`

1. Expand cache, swap, CPU and memory groups. Use the tab menu to expose groups hidden by default.
2. Set a shorter update interval for brief stalls or increase history duration to keep an entire operation visible.
3. Reset cumulative statistics, repeat the operation and compare cache occupancy with swap reads and writes. A large swap file alone does not establish active I/O.

![Activity · Cache limit · History](./assets/diagram.svg)

4. If repeated disk traffic coincides with a full cache, review **Tile cache size** in Preferences under System Resources. Leave memory for the OS and other processes.
5. Start recording for a performance log. Add a named marker before a slow operation and stop recording after it finishes.
