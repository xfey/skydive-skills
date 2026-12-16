---
name: autocad-stretch-selection
title: "Stretch by crossing vertices"
description: "Displace only selected ends while keeping adjacent segments connected."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Crossing Selection", "STRETCH", "S", "SELECT", "CP"]
sources:
  - title: "AutoCAD · STRETCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F000A502-D39E-4D31-A8E2-4A626473FB72.htm"
  - title: "AutoCAD · SELECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0DD5DA73-9DC5-4424-8FED-7BBE3BE52A4D.htm"
  - title: "AutoCAD · The Stretch and Lengthen Commands"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-19FDC9E4-049E-40BA-AB6D-58A4C2557570.htm"
  - title: "AutoCAD for Mac · STRETCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1FF89EA7-6A5B-4168-B0CF-D62825BBB57E.htm"
---

# Stretch by crossing vertices

`STRETCH` (`S`) at **Home → Modify → Stretch** (Mac **Modify → Stretch**) uses a crossing selection to decide which vertices move.

- Drag a right-to-left crossing or type `C`. Enclose the endpoints to move and leave the fixed endpoints outside.

- `CP` wraps an irregular group. A segment crossing the polygon without any vertex inside has no endpoint to displace.

![One end inside · Both ends inside · No ends inside](./assets/controls.svg)

- Fully enclosed or individually picked objects move as units. Circles and blocks cannot be stretched by cutting across their outlines.

- Press **Enter**, pick a base and enter `@25,0` to displace included points 25 along UCS X. The base need not be on the boundary.

- For a second independent zone repeat `STRETCH`. An enclosing window around the whole object produces a translation.
