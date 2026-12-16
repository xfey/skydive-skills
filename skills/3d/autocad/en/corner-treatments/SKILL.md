---
name: autocad-corner-treatments
title: "Fillet radii and chamfer setbacks"
description: "Join corners sharply, with a tangent arc or with a bevel."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Radius", "FILLET", "F", "CHA", "CHAMFER"]
sources:
  - title: "AutoCAD · FILLET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-64F8B700-23B3-4BD6-8C03-66121AA13E8F.htm"
  - title: "AutoCAD · CHAMFER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B1DCF991-90A7-4DB0-96FC-BDA3FB76337C.htm"
  - title: "AutoCAD for Mac · FILLET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C5530CBC-0402-439E-842D-AF5795B903C2.htm"
  - title: "AutoCAD for Mac · CHAMFER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-46A24BD8-85EA-4F48-BFD0-9E9E0A336094.htm"
---

# Fillet radii and chamfer setbacks

`FILLET` (`F`) → **Radius** sets a tangent arc. `CHAMFER` (`CHA`) cuts a straight bevel. Both are under **Modify** on Mac and **Home → Modify** on Windows.

- Pick each line on the side to keep. **Trim** changes the originals to meet the new edge. **No Trim** keeps their lengths.

- With trimming on, radius 0 extends or trims intersecting directions to a sharp corner. **Shift** during the second pick temporarily forces a sharp join.

![Sharp / R = 0 · Tangent / R > 0 · Bevel / D1, D2](./assets/controls.svg)

- Chamfer **Distance** assigns setbacks in selection order. **Angle** takes a distance along the first line and an angle relative to it.

- **Polyline** processes eligible corners of one 2D polyline. Short segments may lack room for the requested radius or distances.

- **Multiple** keeps the command active for more pairs. Change the radius or distances between picks of successive pairs.
