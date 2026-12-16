---
name: cinema-4d-motion-clips
title: "Motion Clips, transitions and Pivot objects"
description: "Reuse a recorded hierarchy as nonlinear clips and align their root motion at a blend."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["NLA", "Motion Source", "Motion Clips", "Pivot"]
sources:
  - title: "Cinema 4D 2026 · Add Motion Clip"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/36839.html"
  - title: "Cinema 4D 2026 · Timeline Motion Mode"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/36876.html"
  - title: "Cinema 4D 2026 · Pivot"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPIVOT.html"
  - title: "Cinema 4D 2026 · Motion System"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/33015.html"
---

# Motion Clips, transitions and Pivot objects

Reuse a recorded hierarchy as nonlinear clips and align their root motion at a blend.

- Select the animated root and use **⇧C → Add Motion Clip**. Set the source range and included hierarchy. The Motion System tag links the object to its motion layers.

- Open **Timeline → Motion Mode**. Drag a Motion Source onto a layer to create another clip instance. Drag the center to move it. Scale the selected time range to change duration.

![Motion Source (Recorded tracks) → Motion Clips (Overlap) → Pivot (Root offset)](./assets/controls.svg)

- Overlap adjacent clips on one layer to crossfade. A longer overlap spreads the blend over more frames. Align matching poses inside that interval before editing the blend curve.

- Assign a **Pivot** to the incoming clip. Disable its green check while positioning the pivot at a shared contact point, then enable it and move or rotate the clip into alignment.
