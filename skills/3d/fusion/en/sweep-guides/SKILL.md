---
name: fusion-sweep-guides
title: "Sweep paths, guide rails and guide surfaces"
description: "Control section rotation, travel and scaling along a spatial path."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sweep", "Guide Rail", "Guide Surface"]
sources:
  - title: "Autodesk Fusion · Sweep a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SWEEP-SOLID.htm"
  - title: "Autodesk Fusion · Sweep reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-SWEEP.htm"
---

# Sweep paths, guide rails and guide surfaces

Use **Design → Solid → Create → Sweep**. A profile on a plane normal to the start of the path gives a square entry.

- **Single Path** follows one curve or chain. **Perpendicular** turns the section with the path. **Parallel** preserves its original orientation.

- **Distance** is a path fraction from 0 to 1. At 0.75 the section travels three quarters of the length. **Twist Angle** rotates it along the route. **Taper Angle** changes its size.

![What guides the section](./assets/controls.svg)

- **Path + Guide Rail** uses a second curve. **Scale** changes both section dimensions with rail separation. **Stretch** changes one direction. **None** uses the guide for orientation alone.

- **Path + Guide Surface** uses a face to guide orientation. If the inside of a bend folds over itself, reduce the profile width or increase the local bend radius.
