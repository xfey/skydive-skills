---
name: autocad-hatch-origin
title: "Pattern scale, hatch origins and gradients"
description: "Register repeating patterns across boundaries and set a gradient’s direction and colors."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Set Origin", "GRADIENT", "H", "HE", "GD", "HATCHEDIT", "HATCH"]
sources:
  - title: "AutoCAD · GRADIENT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1AE69094-DFEF-4361-9B1D-E3F5448CCB02.htm"
  - title: "AutoCAD · Hatch Creation Ribbon Contextual Tab"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CF9C88AB-CD49-44A4-8A85-C26F60B828DA.htm"
  - title: "AutoCAD · HATCHEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2424838A-4B9D-4577-84E7-AE7949DA31AF.htm"
  - title: "AutoCAD for Mac · HATCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1842ECE0-F4C5-4AFE-9B33-0C9E04CD5DFA.htm"
---

# Pattern scale, hatch origins and gradients

`HATCH` (`H`) → **Pattern** selects a pattern or solid. On Mac use **Draw → Hatch**. `HATCHEDIT` (`HE`) edits an existing fill.

- Raise **Scale** to increase repeat spacing. **Angle** rotates the pattern relative to its definition. User-defined hatches expose spacing directly.

- **Origin → Set Origin** takes a point for pattern alignment. Give adjacent hatches the same scale, angle and origin to continue lines across the seam.

![Different origins · Shared origin · Two colors](./assets/controls.svg)

- **Match Properties** can reuse the source hatch origin or keep the current one. The choice matters when matching staggered patterns.

- `GRADIENT` (`GD`) uses one color with a tint or shade, or blends two colors. Pick a distribution, set **Angle** and toggle **Centered** to shift the transition.
