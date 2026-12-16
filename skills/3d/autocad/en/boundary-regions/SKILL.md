---
name: autocad-boundary-regions
title: "Boundary detection and planar regions"
description: "Trace an enclosure without redrawing it and subtract holes as regions."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Region", "BOUNDARY", "BO", "REG", "REGION", "SUBTRACT", "DELOBJ"]
sources:
  - title: "AutoCAD · BOUNDARY (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5072D0D0-5DB7-4649-8B2F-1FD5A3FA3643.htm"
  - title: "AutoCAD · REGION (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ADD055CD-D351-424C-91F0-B8E5526B106C.htm"
  - title: "AutoCAD · SUBTRACT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-14872FC1-8827-4D3B-978E-20936F9A78E5.htm"
  - title: "AutoCAD for Mac · BOUNDARY (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D7A1EA7A-D1FD-4275-9742-BC077B601363.htm"
---

# Boundary detection and planar regions

`BOUNDARY` (`BO`) opens **Boundary Creation** (Mac **Draw → Boundary**). Pick **Polyline** for an editable outline or **Region** for planar Boolean operations.

- Use **Boundary set → New** to limit candidates in dense linework. Pick an internal point. The resulting object overlays the original edges.

- Enable **Island detection** for nested outlines. Disable it to trace the enclosing loop while ignoring enclosed objects.

![Pick inside / BO · Separate regions · Subtract inner](./assets/controls.svg)

- `REGION` (`REG`) takes selected closed coplanar loops directly. Each valid loop produces a separate region. Self-intersections fail.

- `DELOBJ=0` preserves source curves during conversion. Check endpoint Z values when a loop only appears closed from above.

- `SUBTRACT` → select the outer region → **Enter** → select hole regions → **Enter**. The result has one net area.
