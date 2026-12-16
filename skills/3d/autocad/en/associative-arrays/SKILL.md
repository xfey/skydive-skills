---
name: autocad-associative-arrays
title: "Rectangular, polar and path arrays"
description: "Control pitch, total span and orientation while retaining an editable array."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Associative Array", "ARRAYRECT", "ARRAYPOLAR", "ARRAYPATH", "ARRAYASSOCIATIVITY"]
sources:
  - title: "AutoCAD · ARRAYRECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BB3DA888-0C3A-4C68-A3ED-E0E528781205.htm"
  - title: "AutoCAD · ARRAYPOLAR (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A6E74297-2CB3-4B1C-A07B-69CD08630052.htm"
  - title: "AutoCAD · ARRAYPATH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D36C46CD-4E17-4A16-A387-C0B158EA5A9E.htm"
  - title: "AutoCAD · ARRAYASSOCIATIVITY (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-298A0544-E6C3-496F-9FA1-12AEC2FF5647.htm"
  - title: "AutoCAD for Mac · ARRAYPATH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-375092A8-A866-4B00-9BC6-3858F85EC366.htm"
---

# Rectangular, polar and path arrays

Use **Home → Modify → Array** (Mac **Modify → Array**). **Associative** or `ARRAYASSOCIATIVITY=1` keeps copies in one editable array.

- `ARRAYRECT` sets columns, rows and levels along three axes. Spacing is measured between corresponding points. Four columns at 20 span 60.

- `ARRAYPOLAR` takes a center and fill angle. For 360° divide by the item count. For an open arc divide the sweep by count minus one.

![Rectangular / pitch · Polar / 6 × 60° · Path / tangent](./assets/controls.svg)

- **Rotate Items** turns each copy about the center. Turn it off to keep copies parallel. The item count includes the original position.

- `ARRAYPATH` takes the objects first, then a curve. **Divide** distributes a set count. **Measure** sets fixed spacing and can fill the entire path.

- **Align Items** follows path tangents. Adjust the base point to control which part of each item rides the curve.
