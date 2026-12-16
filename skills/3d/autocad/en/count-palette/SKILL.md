---
name: autocad-count-palette
title: "Count areas, instance review and count tables"
description: "Inspect highlighted occurrences and insert selected totals into a drawing."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Count Palette", "COUNT", "COUNTLIST", "REGEN"]
sources:
  - title: "AutoCAD · COUNT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3A0C3460-6ABC-4D13-BF1F-D2BFCD399851.htm"
  - title: "AutoCAD · COUNTLIST (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-86778E28-1E40-4C06-80E8-FDEF2F0E3D38.htm"
  - title: "AutoCAD · Count Blocks Quickly"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-D5D02903-27D4-4AF0-AAE6-82CF97C7E411.htm"
  - title: "AutoCAD for Mac · COUNTLIST (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-DA246E07-6D5A-4968-9A09-5F855D7C660C.htm"
---

# Count areas, instance review and count tables

`COUNTLIST` opens **Count** via **View → Palettes → Count** (Mac **Window → Count**). The palette lists blocks and counts for the current model.

- Choose a block name to highlight occurrences. For a sample object select it and use **Count Selection** or run `COUNT` (Mac **Tools → Count**).

- Specify opposite corners for a rectangular count area. **Polygonal** follows a custom outline. **Entire model space** resets the scope.

![Model / 6 · Count area / 4 · By type / 3 + 1](./assets/controls.svg)

- Use the Count toolbar arrows to step through highlighted instances. Open the error list to locate overlapping, exploded or renamed candidates.

- **Insert Count Field** places the active total. Refresh it with `REGEN`. In the palette choose **Create Table**, check the desired blocks and pick the table location.
