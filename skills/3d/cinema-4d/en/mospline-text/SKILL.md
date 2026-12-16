---
name: cinema-4d-mospline-text
title: "MoSpline growth and Text effector levels"
description: "Animate spline intervals or assign transforms at the letter, word, line and whole-text levels."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoText", "MoSpline", "Sweep", "Text"]
sources:
  - title: "Cinema 4D 2026 · MoSpline · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOSPLINE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Text · Letters"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_TEXT-MGTEXTOBJECT_GROUPCHAR.html"
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
---

# MoSpline growth and Text effector levels

Animate spline intervals or assign transforms at the letter, word, line and whole-text levels.

- In **MoGraph → MoSpline → Object**, Simple generates strands, Spline processes a linked source and Turtle interprets growth rules. Increase Steps in Simple for tighter curvature.

- Animate **End** from 0% to 100%. Use Grow Mode to treat the entire spline as one interval or grow each segment separately. Feed MoSpline into a Sweep after the profile.

![MoSpline (Start → End) · Sweep (Section + path) · Text (Axis per level)](./assets/controls.svg)

- Use **⇧C → Text** for the extruded MoGraph object formerly known as MoText. Text Spline supplies outlines for a separate generator. Set Depth on Text for extrusion.

- Drag an effector to **Letters** for individual rotations or **Words** for grouped motion. Each level has its own Axis. Move that pivot toward the baseline for a hinged rotation.
