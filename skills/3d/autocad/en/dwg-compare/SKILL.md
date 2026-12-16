---
name: autocad-dwg-compare
title: "DWG Compare, imports and snapshots"
description: "Read difference sets, bring selected changes into the host and export a comparison."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["DWG Compare", "COMPARE", "COMPAREIMPORT", "COMPAREEXPORT", "COMPARECLOSE"]
sources:
  - title: "AutoCAD · COMPARE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4B96F5FD-C9CF-4E2E-996E-E00914F8D99E.htm"
  - title: "AutoCAD · COMPAREIMPORT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A1EC80D4-173A-4D1B-8922-3B6A9E98FFE9.htm"
  - title: "AutoCAD · COMPAREEXPORT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-21DDB9BA-29E4-4781-BBC5-D5D800B371BA.htm"
  - title: "AutoCAD · About Comparing Differences Between Drawings (DWG Compare)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2D69E78D-5C82-464F-B864-CD29D5720EB9.htm"
  - title: "AutoCAD for Mac · COMPARE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E57ABE9-D22F-4CFD-A2CA-02499EBBAFC3.htm"
---

# DWG Compare, imports and snapshots

`COMPARE` (Mac **File → DWG Compare**) uses the open drawing as current. Choose a second DWG to display the **DWG Compare** toolbar.

- Open **Settings** to read the colors for current-only, compared-only and common geometry. Toggle categories to isolate additions and omissions.

- Revision clouds group nearby differences. Adjust cloud margin and use previous/next arrows to move between change sets. Filter text or hatches when needed.

![Current only · Compared only · Difference set](./assets/controls.svg)

- `COMPAREIMPORT` accepts objects unique to the compared drawing during comparison. Importing a changed outline can leave the older outline beside it.

- `COMPAREEXPORT` writes a snapshot DWG of overlapping blocks with difference colors. `COMPARECLOSE` exits comparison. Imported objects remain in the current drawing.
