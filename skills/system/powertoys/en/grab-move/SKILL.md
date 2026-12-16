---
name: powertoys-grab-move
title: "Move and resize from inside a window"
description: "Select the active edge from the drag origin and reserve modifiers for specific apps."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Grab And Move", "Modifier key", "Resize"]
sources:
  - title: "Grab And Move · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/grab-and-move"
---

# Move and resize from inside a window

Select the active edge from the drag origin and reserve modifiers for specific apps.

1. Enable **PowerToys Settings > Grab And Move**. Hold **Alt** and left-drag anywhere inside the window to move it. The activation modifier can also be **Win**.

2. Enable **Resize windows with the modifier key + right-click**. **Alt+right-drag** resizes from the edge or corner nearest the starting point.

3. On builds offering **Opposite-edge resize modifier**, hold **Alt+Ctrl** and drag with either button to resize the opposite edge. Change the extra modifier to **Shift** or disable that gesture if it collides with input switching.

![Move — Alt + left drag → Nearest edge — Alt + right drag → Opposite edge — Alt + Ctrl + drag](./assets/diagram.svg)

4. Turn on **Show window geometry** for position and size readouts. Suppress the Alt menu if it appears on release.

5. **Excluded apps** protects named windows from movement. **Excluded apps (for modifier)** passes the modifier to the foreground app. Enter one name per line.
