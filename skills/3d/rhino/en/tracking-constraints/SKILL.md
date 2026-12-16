---
name: rhino-tracking-constraints
title: "SmartTrack, Ortho and Elevator mode"
description: "Combine temporary guides, angle constraints and an explicit height pick."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SmartTrack", "Ortho", "OrthoAngle", "Elevator"]
sources:
  - title: "McNeel · Rhino 8 · SmartTrack"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/options/modeling_aids_smarttrack.htm"
  - title: "McNeel · Rhino 8 · Ortho"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/ortho.htm"
  - title: "McNeel · Rhino 8 · Accurate drawing"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/user_interface/accurate_modeling.htm"
---

# SmartTrack, Ortho and Elevator mode

Use the status bar to combine **SmartTrack** (`_SmartTrack`) with active object snaps. A tracked point supplies a reference without ending the pick.

- Hover over End, Point, Mid, Cen or Vertex to acquire a smart point. Tap ⌘ (Windows Ctrl) to place one manually, twice to clear all. Acquire another, then follow the tracking lines to their intersection. Adjust delay and maximum points under **Modeling Aids → SmartTrack and Guides**.

- **Ortho** (`_Ortho`) restricts directions to increments set by `_OrthoAngle`. Hold Shift to reverse Ortho temporarily. Press Tab while pointing to lock a particular direction.

![SmartTrack, Ortho and Elevator mode · SmartTrack / Ortho / Elevator](./assets/controls.svg)

- At a point prompt use **⌘+Click** (Windows **Ctrl+Click**) for the base of an elevator. Release the key, then pick or type a height along the CPlane normal.

- Type `r8,2,0` for a displacement from the previous point, `8,2,0` for a CPlane coordinate or `w8,2,0` for world coordinates.
