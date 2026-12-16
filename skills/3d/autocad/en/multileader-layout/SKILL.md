---
name: autocad-multileader-layout
title: "Align and collect multileaders"
description: "Distribute separate labels or collect block symbols on one leader."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Collect Multileaders", "MLEADERALIGN", "MLA", "MLC", "MLEADERCOLLECT"]
sources:
  - title: "AutoCAD · MLEADERALIGN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-14A45038-97CF-4583-9803-75EECF72CD13.htm"
  - title: "AutoCAD · MLEADERCOLLECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CFD5E822-9F89-475D-8724-E0843EE4C5D4.htm"
  - title: "AutoCAD for Mac · MLEADERCOLLECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-CFD5E822-9F89-475D-8724-E0843EE4C5D4.htm"
---

# Align and collect multileaders

`MLEADERALIGN` (`MLA`) at **Annotate → Leaders → Align** takes existing multileaders. Press **Enter** and choose a reference multileader for the alignment.

- Specify the direction from the reference. **Use Current Spacing** keeps existing intervals. **Specify Spacing** controls clearance between content extents.

- **Distribute** spaces content evenly between two points. **Make Leader Segments Parallel** coordinates the final segments.

![Separate labels · Align / distribute · Collect / blocks](./assets/controls.svg)

- `MLEADERCOLLECT` (`MLC`) (Mac **Modify → Object → Multileader → Collect**) requires block content. Text multileaders can be aligned individually.

- Choose **Horizontal**, **Vertical** or **Wrap**, then place the group by its upper-left corner. Collected symbols share a single leader.
