---
name: rhino-extrude-pushpull
title: "ExtrudeCrv profiles and PushPull regions"
description: "Choose between a separate extrusion and an interactive face addition or recess."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ExtrudeCrv", "PushPull", "Extrusion", "Extend", "Solid"]
sources:
  - title: "McNeel · Rhino 8 · ExtrudeCrv"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/extrudecrv.htm"
  - title: "McNeel · Rhino 8 · PushPull"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/pushpull.htm"
---

# ExtrudeCrv profiles and PushPull regions

**Solid → Extrude Planar Curve → Straight** (`_ExtrudeCrv`) builds from curves. Rhino 8 **Solid → PushPull** (`_PushPull`) edits a face in place.

- With a closed planar profile set **Solid=Yes** to cap both ends. Use **Direction** for an oblique extrusion, **BothSides** for a centered one or **ToBoundary** for a limiting object.

- For PushPull select a face with curves lying on it. Click bounded regions to toggle inclusion. **Invert** swaps regions when there are at least three.

![ExtrudeCrv profiles and PushPull regions · ExtrudeCrv / PushPull · add / PushPull · cut](./assets/controls.svg)

- Move the cursor toward the positive distance before entering a number. Red preview means removal. The scripted `_-PushPull` uses the surface normal as positive.

- Where all surrounding surfaces are planar, **Mode → Extend** lengthens or shortens them. **Extrude** creates new sides and leaves existing neighbors in place.
