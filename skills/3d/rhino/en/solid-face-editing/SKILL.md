---
name: rhino-solid-face-editing
title: "Solid grips, face movement and WireCut depth"
description: "Change a polysurface through edge endpoints, a whole face or a swept cutting profile."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SolidPtOn", "MoveFace", "WireCut"]
sources:
  - title: "McNeel · Rhino 8 · PointsOn"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/pointson.htm"
  - title: "McNeel · Rhino 8 · MoveFace"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/moveface.htm"
  - title: "McNeel · Rhino 8 · WireCut"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/wirecut.htm"
---

# Solid grips, face movement and WireCut depth

Use **Solid → Solid Edit Tools** for local changes to a joined polysurface.

- **Turn On Points** (`_SolidPtOn`) exposes edge-end grips even on a closed solid. Moving one can reshape several incident faces. Select a complete row to move a boundary together.

- **Move Face** (`_MoveFace`) adjusts neighboring faces. Use **Normal** for perpendicular travel or **ToBoundary** for a stop. Planar and simply extendable neighbors are the most predictable.

![Solid grips, face movement and WireCut depth · SolidPtOn / MoveFace / WireCut](./assets/controls.svg)

- For **Wire Cut** (`_WireCut`), select cutting curves, finish selection, then pick the polysurface. Specify direction and depth or press Enter to cut through.

- Open cutters prompt for a second depth. Pick the piece to discard, use **Flip** to swap sides or **KeepAll** for separate pieces.
