---
name: autocad-array-items
title: "Array source edits and item overrides"
description: "Propagate a source change, replace selected items and reset exceptions."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Item Overrides", "ARRAYEDIT", "ARRAYASSOCIATIVITY", "ARRAYCLOSE", "EXPLODE"]
sources:
  - title: "AutoCAD · ARRAYEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BD2D21A1-ED66-4A1A-B1DE-551D41C5D7E3.htm"
  - title: "AutoCAD · ARRAYASSOCIATIVITY (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-298A0544-E6C3-496F-9FA1-12AEC2FF5647.htm"
  - title: "AutoCAD for Mac · ARRAYEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1D0F6016-F4DC-44BA-A517-B116D8CFC141.htm"
---

# Array source edits and item overrides

`ARRAYEDIT` accepts an associative array. Select the array for **Array Editor** controls on Windows or use **Drafting → Modify → Array Edit** in Mac Tool Sets.

- Change row count or spacing on the whole array. On Windows **Ctrl+click** an individual item to move, rotate or erase only that occurrence.

- **Source** asks for an item. Edit its geometry in place, then `ARRAYCLOSE` → **Save**. All items using this source update together.

![Source edit · Replace one · Reset items](./assets/controls.svg)

- **Replace** takes replacement objects, a base point and target items. Match the original anchor to prevent an unintended shift.

- **Reset** restores deleted items and clears individual overrides across the array. It retains the current source definition.

- `EXPLODE` breaks the array into independent objects. Array grips, propagation and Reset then disappear.
