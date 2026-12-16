---
name: fusion-drawing-parts-list
title: "Parts list levels, balloons and sheet export"
description: "Connect a drawing BOM to an assembly view and publish selected sheets as PDF or a DWG drawing."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Parts List", "Balloon", "PDF", "DWG"]
sources:
  - title: "Autodesk Fusion · Create a parts list"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-CREATE-PARTS-LIST.htm"
  - title: "Autodesk Fusion · Create balloons"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-CREATE-BALLOON.htm"
  - title: "Autodesk Fusion · Export to PDF"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-EXPORT-PDF.htm"
  - title: "Autodesk Fusion · Export to DWG"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-EXPORT-DWG.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Parts list levels, balloons and sheet export

In **Drawing → Tables → Parts List**, pick the assembly view to supply the bill of materials. Position the table on the sheet.

- Under **Structure**, **First Level** lists direct children. **All Levels** includes nested components. Double-click the table to change its direction, mass units or precision.

- Placing a parts list adds balloons to its view. For another callout press **B** for **Tables → Balloon**, pick a component edge and place the leader. The number identifies the item row.

![From component to sheet](./assets/controls.svg)

- **Export → Export PDF** accepts the current sheet, selected sheets, a range or all sheets. Use **Lineweights** to include plotted widths.

- For a CAD sheet use **Export → Export DWG** and choose **Simplified DWG** or **AutoCAD DWG**. Fusion outputs DWG 2013 format.
