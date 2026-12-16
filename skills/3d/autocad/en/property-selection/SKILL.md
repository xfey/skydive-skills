---
name: autocad-property-selection
title: "Quick Select and Select Similar"
description: "Filter by an explicit property or match examples by layer, style and name."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Quick Select", "QSELECT", "SELECTSIMILAR", "SELECTSIMILARMODE"]
sources:
  - title: "AutoCAD · QSELECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-40893D34-ADBE-406A-8993-9035F2771F1D.htm"
  - title: "AutoCAD · Quick Select Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-84E1116E-DEAE-4A0B-9364-F61DACF5C300.htm"
  - title: "AutoCAD · SELECTSIMILAR (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C160A9C9-1287-4111-8D27-05AFBAA7C29F.htm"
  - title: "AutoCAD · SELECTSIMILARMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B5E03A31-ADA0-4374-B75E-0F3D26F4EB49.htm"
  - title: "AutoCAD for Mac · About Selecting Objects Based on Shared Properties"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-FBBA809F-9BD4-4A34-B671-0B8A920B18A4.htm"
---

# Quick Select and Select Similar

`QSELECT` (**Quick Select**) builds a selection without a sample. On Windows use **Home → Utilities → Quick Select** or the button in Properties.

- Set **Apply to** to Entire drawing or Current selection. Pick **Object type** first so **Properties** lists the relevant fields.

- Choose an operator and value. **Include in new selection set** keeps matches. **Exclude from new selection set** keeps the complement. **Append to current selection set** forms a union.

![All objects · Type / circle · Type + color](./assets/controls.svg)

- For an intersection, run a second filter over the current selection without appending. Nested objects inside block references are outside the filter scope.

- `SELECTSIMILAR` → **Settings** controls sample matching. Alternatively select a sample and right-click **Select Similar**. Object type always participates.

- `SELECTSIMILARMODE` defaults to 130, layer (2) plus reference name (128). Add 1 for color or 64 for object style. Zero compares type alone.
