---
name: fusion-sketch-repetition
title: "Sketch mirror and pattern spacing"
description: "Reflect curves across a construction line and distribute copies over a span or angle."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Mirror", "Rectangular Pattern", "Circular Pattern"]
sources:
  - title: "Autodesk Fusion · Mirror sketch geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-MIRROR.htm"
  - title: "Autodesk Fusion · Create a rectangular sketch pattern"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-RECTANGULAR-PATTERN.htm"
  - title: "Autodesk Fusion · Create a circular sketch pattern"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-CIRCULAR-PATTERN.htm"
---

# Sketch mirror and pattern spacing

Use **Sketch → Create** to repeat curves inside one sketch. Pattern the solid feature if each occurrence needs its own end calculation.

- In **Mirror** select the source curves, activate **Mirror Line** and pick a straight line or axis. A construction line keeps the axis out of the profile.

- **Rectangular Pattern** uses one or two directions. **Quantity** counts the seed. With four positions, **Spacing** of 10 mm equals **Extent** of 30 mm.

![Seed and repeated geometry](./assets/controls.svg)

- In **Circular Pattern** pick **Center Point**. **Full** divides 360° by the count. For a partial arc, **Angle** places the first and last positions at the ends of the total angle.

- Use **Symmetric** to distribute around the original. Enable **Suppress** and clear individual occurrences to skip positions without changing the pitch.
