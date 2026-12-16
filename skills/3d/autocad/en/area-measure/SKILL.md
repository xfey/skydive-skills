---
name: autocad-area-measure
title: "Quick measurements and net area"
description: "Read dynamic distances, sum enclosed areas and deduct openings."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Net Area", "AREA", "MEA", "AA", "MEASUREGEOM"]
sources:
  - title: "AutoCAD · AREA (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0591351F-8750-425C-9F1C-98B1C73D9D55.htm"
  - title: "AutoCAD · MEASUREGEOM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5D5B0EE1-DD90-47AE-8A55-642FBFF5E4E4.htm"
  - title: "AutoCAD for Mac · MEASUREGEOM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-5D5B0EE1-DD90-47AE-8A55-642FBFF5E4E4.htm"
---

# Quick measurements and net area

`MEASUREGEOM` (`MEA`) at **Home → Utilities → Measure** (Mac **Tools → Inquiry**) offers **Quick**, Distance, Radius, Angle, Area and Volume.

- Use **Quick** in a 2D plan with World UCS and 2D Wireframe. Hover near edges for dimensions. Click inside a closed area for area and perimeter.

- **Shift+click** more enclosed areas to adjust the highlighted total. For explicit endpoints use **Distance** and snap both points.

![Gross / 100 × 60 · Opening / 20 × 20 · Net / 5600](./assets/controls.svg)

- `AREA` (`AA`) → **Object** measures a closed polyline, circle or region. An open polyline’s area assumes a straight closing chord.

- Choose **Add area → Object**, select outer loops, end selection, then **Subtract area → Object** and select openings. Read the running total.

- Area uses squared drawing units. Divide mm² by 1,000,000 for m². Length precision alone cannot change the units.
