---
name: cinema-4d-timeline-tangents
title: "Dope Sheet timing and F-Curve tangents"
description: "Retime keys as a group, then shape the speed entering and leaving each key."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Dope Sheet", "Auto Tangents", "Break Tangents"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · F-Curves"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/10617.html"
  - title: "Cinema 4D 2026 · Value Key · Key properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CKVALUE-ID_VKEY_PROPERTIES.html"
---

# Dope Sheet timing and F-Curve tangents

Retime keys as a group, then shape the speed entering and leaving each key.

- Open Timeline with **⇧F3**. In Dope Sheet select key columns and drag horizontally to preserve channel alignment. **Tab** switches to F-Curves. **S** frames the selection.

- Horizontal distance is elapsed time, vertical distance is value change. The slope gives speed. Use Linear for constant rate or Step for a held value until the next key.

![Dope Sheet (⇧F3 · Tab) · Auto Tangents (A · Weighted) · Break Tangents (B · Independent)](./assets/controls.svg)

- On spline keys press **A** for Auto Tangents. Enable Weighted Tangent to scale each handle with the spacing to its neighbor. **C** clamps overshoot in the curve editor.

- Press **B** to break tangent coupling. **0** makes handles horizontal for zero slope. **L** collapses their length to zero, allowing an abrupt corner. These shortcuts depend on Timeline focus.
