---
name: cinema-4d-path-animation
title: "Align to Spline, Target and Vibrate tags"
description: "Separate path position, aiming and secondary movement across a small hierarchy."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Align to Spline", "Target", "Vibrate"]
sources:
  - title: "Cinema 4D 2026 · Align to Spline Expression · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TALIGNTOSPLINE-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Target Expression"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TTARGETEXPRESSION.html"
  - title: "Cinema 4D 2026 · Vibrate Expression · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TVIBRATE-ID_TAGPROPERTIES.html"
---

# Align to Spline, Target and Vibrate tags

Separate path position, aiming and secondary movement across a small hierarchy.

- On a Null use **⇧C → Align to Spline**. Link Spline Path and animate Position from 0% to 100%. Use uniform intermediate points and linear keys for more even travel.

- Enable **Tangential** and choose the forward Axis to follow bends. A second spline in Rail Path controls roll. On multi-segment paths choose Segment explicitly.

![Align to Spline (0% → 100%) → Target (Up vector) → Vibrate (Relative)](./assets/controls.svg)

- For independent aim leave Tangential off and put **Target** on the child. Link a target and an up vector object outside the line of sight to stabilize roll.

- On a further child enable **Vibrate → Relative** to add motion around local axes. Amplitude controls excursion, Frequency controls rate and Seed changes the random pattern. Regular Pulse gives periodic motion.
