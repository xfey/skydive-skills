---
name: autocad-flatten-elevation
title: "Flatten to world XY and diagnose stray Z"
description: "Resolve false top-view intersections and distinguish elevation from projection."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Elevation", "FLATTEN", "DI", "PLAN", "UCS", "DIST"]
sources:
  - title: "AutoCAD · FLATTEN (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-84039380-7A83-4969-9465-73C6C8784C1E.htm"
  - title: "AutoCAD · PLAN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3779DF52-AA24-47D2-B72C-018D4A9011DD.htm"
  - title: "AutoCAD · UCS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
  - title: "AutoCAD for Mac · FLATTEN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E2744A7-AAB9-4AE9-9614-5697668C3238.htm"
---

# Flatten to world XY and diagnose stray Z

Inspect **Properties** (**⌘5** Mac, **Ctrl+1** Windows). Lines have Start Z and End Z. Planar polylines have Elevation. A top view can conceal differences.

- Snap `DIST` (`DI`) to the two suspect points and inspect ΔZ in world coordinates. **Apparent Intersection** can find a projected crossing even where **Intersection** fails.

- For horizontal linework set both endpoint Z values or the planar object’s elevation to 0. Thickness is an independent extrusion property.

![Side / different Z · Top / apparent · Flatten / Z = 0](./assets/controls.svg)

- For world XY projection run `UCS` → **World**, then `PLAN` → **World**. `FLATTEN` projects onto the current viewing plane. An oblique view changes the result.

- Run `FLATTEN` on the selected linework (Windows Express Tools, Mac **Modify → Flatten Objects**). Decline hidden-line removal to retain projected edges. Projection can change object types.
