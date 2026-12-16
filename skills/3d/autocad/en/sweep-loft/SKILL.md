---
name: autocad-sweep-loft
title: "Sweep paths and loft guides"
description: "Move a profile along a curve or interpolate between ordered cross sections."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Guides", "SWEEP", "LOFT"]
sources:
  - title: "AutoCAD · SWEEP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2391CE97-3794-402C-8BC1-E2DCB452DD13.htm"
  - title: "AutoCAD · LOFT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0A041818-2E32-4212-A3D8-CE0361C3D229.htm"
  - title: "AutoCAD for Mac · SWEEP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2391CE97-3794-402C-8BC1-E2DCB452DD13.htm"
  - title: "AutoCAD for Mac · LOFT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0A041818-2E32-4212-A3D8-CE0361C3D229.htm"
---

# Sweep paths and loft guides

`SWEEP` (Mac **Draw → 3D Modeling → Sweep**) takes a profile set, **Enter**, then a path. Closed profiles in Solid mode form solids. Open profiles form surfaces.

- **Alignment** makes the profile normal to the starting tangent. **Base point** identifies the profile point that follows the path.

- **Scale** sets the end factor. **Twist** specifies total rotation along the path. Tight bends can cause a large section to overlap itself.

![Sweep / one profile · Loft / sections · Loft / guides](./assets/controls.svg)

- `LOFT` takes at least two cross sections in traversal order. Select corresponding sides consistently to reduce twisting. **Cross Sections Only** interpolates directly.

- **Guides** must intersect every section, starting on the first and ending on the last. **Path** uses a single curve intersecting every section plane.
