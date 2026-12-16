---
name: autocad-sheet-sets
title: "Sheet Set Manager and layout membership"
description: "Organize layouts from several DWGs into a numbered sheet list."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sheet Set Manager", "SHEETSET", "SSM", "DST"]
sources:
  - title: "AutoCAD · SHEETSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EF38E77D-1938-40EC-ACBE-2CC715AEC6E0.htm"
  - title: "AutoCAD · Sheet Set Manager"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9751A902-27DC-4BCD-8D3D-585478B213DD.htm"
  - title: "AutoCAD · About Sheet Sets"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-34D889BC-19AD-4CD1-ADB1-F359D9B515FB.htm"
  - title: "AutoCAD · About Page Setups and the Sheet Creation Template"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-FBE7EA6E-4E78-4FDB-B758-45D5F6A395F2.htm"
  - title: "AutoCAD for Mac · SHEETSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C7807204-55D6-4A94-8AC7-F77821914F5B.htm"
---

# Sheet Set Manager and layout membership

`SHEETSET` (`SSM`) opens **Sheet Set Manager** (**Ctrl+4** Windows, **⌘8** Mac under **Window**). A sheet references one layout in a DWG.

- Open a `.dst` sheet set. The DST stores organization and links. The referenced drawings hold geometry and layouts.

- In Windows **Sheet List** choose **New Sheet Set** from the set control. Start from existing drawings to select layouts, or use an example set for its structure.

![DWG layouts · DST / subsets · Sheet order](./assets/controls.svg)

- Right-click the set or subset → **Import Layout as Sheet** for existing layouts. **New Sheet** uses the sheet creation template and storage location in properties.

- Use **Rename & Renumber** and drag sheets into issue order. Double-click a sheet to open its layout. Publish the selected subset or entire set.
