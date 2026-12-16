---
name: autocad-data-extraction
title: "Data Extraction to a table and CSV"
description: "Group attribute rows, preserve counts and reuse extraction settings across drawings."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Data Extraction", "DATAEXTRACTION", "DX", "DXEX", "CSV"]
sources:
  - title: "AutoCAD · DATAEXTRACTION (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5A39FFE8-10AC-4AE5-8EF4-D097C8261D1A.htm"
  - title: "AutoCAD · About Data Extraction"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B0D32260-45E3-4643-B574-7F6C31579B68.htm"
  - title: "AutoCAD · About Exporting Extracted Data"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-39165928-A505-464B-8536-5817BA9DEC27.htm"
  - title: "AutoCAD · About Updating Extracted Data"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A4B8BDF9-5DDA-48F6-B535-B8801A66871E.htm"
  - title: "AutoCAD · Have You Tried: Attribute Extraction"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-D9FCC3B0-AD0B-49CD-9A64-D3A2CE682903.htm"
---

# Data Extraction to a table and CSV

Windows **Insert → Linking & Extraction → Extract Data** runs `DATAEXTRACTION` (`DX`). Create a new extraction and save the AutoCAD 2026 settings as `.dxex`.

- **Define Data Source** accepts selected objects, drawings or folders. Review nested blocks and xrefs in Settings so the scope matches the intended count.

- **Select Objects** filters block names and object types. **Select Properties** adds attribute tags, geometry or drawing fields as columns.

![Rows / A, A, B · Group / A × 2 · Table + CSV](./assets/controls.svg)

- In **Refine Data**, remove unique position columns before **Combine identical rows**. Keep **Show count column** to retain quantities.

- **Choose Output** allows an in-drawing table, external CSV or both. Select a table style, finish and pick an insertion point if prompted.

- Refresh a linked table after source edits. Regenerate CSV for a new snapshot. Mac **Count** supplies local totals without the Windows extraction wizard.
