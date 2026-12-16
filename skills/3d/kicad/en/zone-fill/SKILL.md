---
name: kicad-zone-fill
title: "Copper zone boundaries, filling and islands"
description: "Control how a zone outline becomes connected copper around pads and tracks."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Copper Zone", "Fill All Zones", "Remove Islands", "B"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Working with zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 9.0 · PCB Editor · Managing zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#managing_zones"
---

# Copper zone boundaries, filling and islands

In the PCB Editor choose **Place → Draw Filled Zones**, **⌥Z** (**Ctrl+Shift+Z** on Windows/Linux). Click the first corner to set layers and net.

- **Close** the polygon by returning to its start or double-clicking the final point. Press **B** to fill all zones. Moving the outline can leave stale copper until refilled.

- **Clearance** keeps other nets away. **Minimum width** removes narrow copper necks. Either setting can prevent a pour from reaching a pad.

![Boundary · Filled copper · Isolated island](./assets/controls.svg)

- **Remove islands** keeps, removes or filters disconnected copper by area. A zone with no electrical connection at all retains its islands.

- **⌘B** (**Ctrl+B** on Windows/Linux) removes fills but retains outlines. Outline display alone changes only visibility. Press **B** to rebuild copper.
