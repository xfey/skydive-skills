---
name: autocad-polyline-edit
title: "Polyline segments, widths and PEDIT joins"
description: "Build one connected path and control endpoint gaps, taper and smoothing."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Join", "PLINE", "PL", "PE", "PEDIT"]
sources:
  - title: "AutoCAD · PLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-11883C70-6435-4F80-8FB4-F6E933B8FD94.htm"
  - title: "AutoCAD · PEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0C422AA9-23DD-4650-AD66-68E9D7989E3F.htm"
  - title: "AutoCAD for Mac · PEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C0E37352-51BE-4B67-B984-069BD5341CCD.htm"
  - title: "AutoCAD for Mac · PLINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-8DDF5E3C-8016-48FB-BFFC-85B0CA9110BC.htm"
---

# Polyline segments, widths and PEDIT joins

`PLINE` (`PL`) starts a single 2D object at **Home → Draw → Polyline** (Mac **Draw → Polyline**). Switch between **Arc** and **Line** without ending it.

- **Width** sets start and end widths for the next segment. The end value becomes the next default. Enter zero twice to return to a hairline path.

- **Close** adds the closing segment and sets the closed flag. Snapping back to the start alone can leave coincident open ends.

![Width / 0 → 12 · Join / Add · Spline fit](./assets/controls.svg)

- `PEDIT` (`PE`) → **Multiple** accepts lines and arcs. Confirm conversion, then **Join** coplanar segments end to end. Set the fuzz distance just above the largest gap to bridge.

- Choose **Jointype** to extend, add a bridge or try both. **Width** in PEDIT assigns a uniform width to the entire polyline.

- **Fit** passes through vertices with arcs. **Spline** uses vertices as a control frame. **Decurve** returns to straight segments.
