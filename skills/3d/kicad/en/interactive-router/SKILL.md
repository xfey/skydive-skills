---
name: kicad-interactive-router
title: "Interactive router modes and track posture"
description: "Choose how the router treats obstacles and steer the first leg of a bend."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Interactive Router", "Highlight Collisions", "Shove", "Walk Around"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Routing tracks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#routing-tracks"
  - title: "KiCad 9.0 · PCB Editor · Interactive router settings"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#interactive-router-settings"
  - title: "KiCad 9.0 · PCB Editor · Track posture"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#track-posture"
---

# Interactive router modes and track posture

Start **Route → Route Single Track** with **X** on a pad, via or track. Open **Route → Interactive Router Settings** to choose collision behavior.

- **Highlight Collisions** follows the cursor and marks conflicts. **Shove** displaces movable tracks while respecting clearance. Locked obstacles constrain the available path.

- **Walk Around** seeks a path around existing copper without displacing it. A blocked corridor can stop the route short of the cursor.

![Highlight · Shove · Walk around](./assets/controls.svg)

- **/** swaps straight-first and diagonal-first posture in 45° routing. Click or press **Enter** to fix segments. **Backspace** retracts the last fixed step.

- **End** fixes the remaining preview and finishes. **Esc** drops the preview and keeps earlier fixed segments. **W** and **Shift+W** cycle preset widths.
