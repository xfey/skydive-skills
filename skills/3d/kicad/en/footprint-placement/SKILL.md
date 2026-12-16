---
name: kicad-footprint-placement
title: "Footprint move, drag, rotate and flip"
description: "Choose a placement pivot and reposition routed footprints with predictable track behavior."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Move", "Drag", "Rotate", "Flip"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Placing and moving footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#placing_and_moving_footprints"
  - title: "KiCad 9.0 · PCB Editor · Editing Footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-editing-footprints"
  - title: "KiCad 9.0 · PCB Editor · Modifying tracks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#modifying-tracks"
---

# Footprint move, drag, rotate and flip

Hover over a footprint in the PCB Editor or select it using the **Footprints** filter. Press **E** for exact position, orientation and side.

- **M** picks up the footprint. The cursor attachment point snaps during placement. Existing tracks stay where they were and the ratsnest updates.

- **D** drags tracks that end at pad origins. Tracks passing through a pad or ending off-center can stay behind. Footprint drag highlights collisions without shoving obstacles.

![Move M · Drag D · Flip F](./assets/controls.svg)

- **R** rotates counterclockwise, **Shift+R** clockwise. The default increment is 90°. Change the rotation step in PCB editing preferences.

- **F** flips the part to the other board side, swapping paired copper and technical layers. Check pin one in the new orientation before placing.
