---
name: autocad-extrude-presspull
title: "Extrusion profiles and Presspull targets"
description: "Predict surfaces, solids and face offsets from the selected geometry."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Taper Angle", "EXTRUDE", "EXT", "PRESSPULL", "DELOBJ"]
sources:
  - title: "AutoCAD · EXTRUDE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-85FD1106-8F10-4EE8-B0FB-99F1E3AEE405.htm"
  - title: "AutoCAD · PRESSPULL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9D072BB2-D97F-41DB-8414-41BC83A16EFA.htm"
  - title: "AutoCAD · DELOBJ (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CB64587F-611E-441E-AB07-14B415BF535F.htm"
  - title: "AutoCAD for Mac · EXTRUDE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-85FD1106-8F10-4EE8-B0FB-99F1E3AEE405.htm"
  - title: "AutoCAD for Mac · PRESSPULL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9D072BB2-D97F-41DB-8414-41BC83A16EFA.htm"
---

# Extrusion profiles and Presspull targets

`EXTRUDE` (`EXT`, Mac **Draw → 3D Modeling → Extrude**) takes selected profiles. **Mode → Solid** makes a solid from a closed planar loop. Open profiles produce surfaces.

- Enter a signed height along the profile normal or use **Direction** with two points. **Taper angle** narrows with a positive angle and widens with a negative one.

- `DELOBJ=0` retains source geometry for reuse. Excessive inward taper can collapse a section before reaching the specified height.

![Open / surface · Closed / solid · Between loops](./assets/controls.svg)

- `PRESSPULL` can pick inside a bounded area formed by separate edges. Pick between nested loops to extrude only the band, then move the pointer or type a height.

- Clicking a solid face extrudes it. **Ctrl+click** offsets the face while adjusting adjacent faces. Use **Multiple** or **Shift+click** for several targets.
