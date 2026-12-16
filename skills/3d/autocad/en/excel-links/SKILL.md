---
name: autocad-excel-links
title: "Excel data links and write-back"
description: "Link a worksheet range and choose the direction of a table update."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Excel Data Link", "DATALINK", "DL", "TB", "DLU", "DATALINKUPDATE", "TABLE"]
sources:
  - title: "AutoCAD · DATALINK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E6AD1DCE-6A0A-4714-808E-FA4D895C2E7B.htm"
  - title: "AutoCAD · New Excel Data Link Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A9C8C253-C947-4C17-BDE8-911FD3360FF5.htm"
  - title: "AutoCAD · DATALINKUPDATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1F8FE1F0-5229-4A5C-B69F-DA47CC9C25A9.htm"
  - title: "AutoCAD for Mac · DATALINK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-078D2728-6380-4F9F-886C-68324BA413BB.htm"
  - title: "AutoCAD for Mac · DATALINKUPDATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-65D36175-133C-4403-B9F5-1D29D3EDE4B0.htm"
---

# Excel data links and write-back

`DATALINK` (`DL`) opens **Data Link Manager** on Windows. Choose **Create a new Excel Data Link**, name it and browse to the workbook. Mac **Insert → Data Link** starts with file selection.

- Excel workbook links require Microsoft Excel. Select a sheet, named range or rectangular range such as `B2:E20`. Set path type and preview the result.

- Choose whether to keep Excel formatting in sync or import it only initially. `TABLE` (`TB`) → **From a data link** inserts the linked cells.

![Excel / source · Update → DWG · Write → Excel](./assets/controls.svg)

- `DATALINKUPDATE` (`DLU`) → **Update Data Link** reads source changes into the DWG. Target a selected table, named link or all links.

- For reverse updates enable **Allow writing to source file** and unlock linked cell content before editing. **Write Data Link** writes the selected table’s changes back to the external file.
