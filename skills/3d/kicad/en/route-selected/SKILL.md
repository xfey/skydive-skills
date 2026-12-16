---
name: kicad-route-selected
title: "Multi-track fanout and sequential routing"
description: "Start successive tracks from a pad selection and control which end routes first."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Route Selected", "Fanout", "Multi-track", "Attempt Finish"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Routing Convenience Functions"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#routing_convenience_functions"
  - title: "KiCad 9.0 · PCB Editor · Automatically completing tracks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#automatically_completing_tracks"
  - title: "KiCad 9.0 · PCB Editor · Modifying tracks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#modifying-tracks"
---

# Multi-track fanout and sequential routing

Select pads in the PCB Editor and right-click **Route Selected** or press **Shift+X**. Selecting footprints instead includes their unrouted pads.

- **Selection order** defines the sequence. Complete each breakout or connection to advance. Pads that already have tracks are skipped.

- **Shift+E** starts at the opposite ratsnest anchor and works toward each selected pad. Use this when the escape path is easier to approach from outside.

![Pad selection · Fanout · Parallel drag](./assets/controls.svg)

- During routing **F** attempts to reach the nearest ratsnest anchor. **Shift+F** attempts to finish selected connections sequentially. If routing pauses, complete the difficult segment manually or skip the current item via the context menu.

- **Esc** ends the queue and retains completed tracks. To reposition several existing tracks together select their parallel segments and drag with **D**.
