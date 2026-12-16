---
name: autocad-grip-editing
title: "Hot grips, edit modes and copies"
description: "Switch transformations around a grip or edit one polyline segment from its menu."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Multifunctional Grips", "GRIPS", "GRIPMULTIFUNCTIONAL"]
sources:
  - title: "AutoCAD · GRIPS (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-97AD30F3-A1A3-4027-91B7-49008841A447.htm"
  - title: "AutoCAD · GRIPMULTIFUNCTIONAL (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A88576CB-7CDD-4DC4-819C-EA0F892E72CB.htm"
  - title: "AutoCAD · Just Grip It!"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-BBEA1F71-EB16-4D49-80D9-970A6909F508.htm"
  - title: "AutoCAD · About Making Multiple Copies With Grips"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BCD1FCDB-67A2-45B0-9679-063505733210.htm"
  - title: "AutoCAD for Mac · About Editing with Grips"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-01DE459C-21A7-4E92-A1D6-E2C36CD89F0C.htm"
---

# Hot grips, edit modes and copies

Select geometry outside a command. `GRIPS=2` includes polyline segment midpoint grips. Click a grip to make it hot. **Shift+click** several grips first, then click one of them to move the group.

- A line endpoint starts **Stretch**. Its midpoint moves the line. A polyline segment midpoint offers segment-specific operations on hover.

- With a hot grip press **Space** to cycle **Stretch → Move → Rotate → Scale → Mirror**. The shortcut menu also switches modes.

![Endpoint / Stretch · Midpoint / Move · Rotate + Copy](./assets/controls.svg)

- Choose **Base point** to relocate the pivot without moving the selection. Supply a second point for displacement or mirror direction.

- Choose **Copy** to retain the original and place repeated results. **Esc** ends editing. Press it again to clear grips.

- `GRIPMULTIFUNCTIONAL` enables **Ctrl** cycling (1), hover menus (2) or both (3). Try **Add Vertex** or **Convert to Arc** on a straight polyline segment.
