---
name: cinema-4d-pose-morph
title: "Pose Morph channels, targets and mixing"
description: "Store reusable point shapes or transforms as poses and animate their strengths independently."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pose Morph", "Base Pose", "Edit", "Animate"]
sources:
  - title: "Cinema 4D 2026 · Pose Morph"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAPOSEMORPH.html"
  - title: "Cinema 4D 2026 · Pose Morph · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAPOSEMORPH-ID_TAGPROPERTIES.html"
---

# Pose Morph channels, targets and mixing

Store reusable point shapes or transforms as poses and animate their strengths independently.

- Add **Character Tags → Pose Morph**. In Basic enable Points for mesh deformation or Position, Scale and Rotation for transforms. Include Hierarchy to capture child channels.

- In **Edit** leave Base Pose as the neutral reference. Choose **Add Pose**, select that pose at full Strength and edit the mesh. Editing Base Pose changes the reference for every target.

![Base Pose (Reference) → Edit (Add Pose) → Animate (Strength 0–100%)](./assets/controls.svg)

- Drag a matching duplicate into Poses for an existing target. Match point count and order for point morphs. Relative mixing adds differences from the base, Absolute uses stored target values.

- Switch to **Animate** and key individual sliders. At 50% a linear point morph travels halfway toward its target. Several relative poses can add beyond the original range.
