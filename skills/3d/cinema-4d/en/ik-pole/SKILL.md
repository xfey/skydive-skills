---
name: cinema-4d-ik-pole
title: "IK endpoints, goals and pole vectors"
description: "Locate the chain, define its target and stabilize the bending plane independently."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["IK", "End", "Goal", "Pole Vector"]
sources:
  - title: "Cinema 4D 2026 · IK · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAIK-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Joint · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCAJOINT-MDATA_MAINGROUP.html"
---

# IK endpoints, goals and pole vectors

Locate the chain, define its target and stabilize the bending plane independently.

- Add **Character Tags → IK** to the first joint and drag the last joint to **End**. A slight initial bend establishes a preferred side for a two-bone chain.

- Press **Add Goal**. Move the generated controller outside the driven hierarchy and animate its position. Keep Stretch off when the total bone length should limit reach.

![End (Last joint) · Goal (Target position) · Pole Vector (Bend plane)](./assets/controls.svg)

- Choose the **2D** solver for planar bending. Use **Add Pole** and offset the pole toward the preferred bend. Collinearity with the root and goal leaves the bend plane ambiguous.

- Adjust Pole Vector Axis or Twist for roll. Match the FK joint rotations to the current pose before keying **IK/FK** to reduce jumps at the switch.
