---
name: cinema-4d-sweep-rails
title: "Sweep order, Spline Wrap and rail controls"
description: "Build a section along a path or bend an existing segmented mesh along spline guides."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sweep", "Spline Wrap", "Spline Rail"]
sources:
  - title: "Cinema 4D 2026 · Sweep object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSWEEP-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Wrap · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_SPLINEWRAP-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spline Rail Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSPLINERAIL-ID_OBJECTPROPERTIES.html"
---

# Sweep order, Spline Wrap and rail controls

Build a section along a path or bend an existing segmented mesh along spline guides.

- In Object Manager give **Sweep** a profile first, path second and optional rail third as siblings. Animate **End Growth** from 0% to 100%. Raise Start Growth to shorten the trailing end.

- **Use Rail Direction** steers the profile toward the rail. **Use Rail Scale** varies size with rail distance. Disable scaling when only orientation should follow it.

![Sweep (Children 1 → 2 → 3) · Spline Wrap (Fit Spline) · Spline Rail (−Z → +Z)](./assets/controls.svg)

- For an existing mesh **⇧+Click** Spline Wrap. Link the path and set Axis along the mesh length. **Fit Spline** stretches to the interval, **Keep Length** preserves length as Offset changes.

- The separate **Spline Rail** deformer accepts one, two or four boundaries. For the Z pair draw both guides from −Z to +Z in the reference frame. Reversed starts can cross the deformation.
