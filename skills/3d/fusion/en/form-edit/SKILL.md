---
name: fusion-form-edit
title: "Edit Form extrusion and T-Spline display modes"
description: "Manipulate a control cage, add faces with a modifier drag and inspect the smoothed result."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Edit Form", "T-Spline", "Display Mode"]
sources:
  - title: "Autodesk Fusion · Create Form reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-5E68A3D4-1871-4F15-A80A-B0ACF3B9864A.htm"
  - title: "Autodesk Fusion · Edit Form reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-DA558854-D0EE-4C36-AD87-AAA743320DB5.htm"
  - title: "Autodesk Fusion · Display Mode reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-654393DA-BCDB-4AAE-A3E1-B2BF8EC1FB5F.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Edit Form extrusion and T-Spline display modes

Enter **Solid → Create → Create Form**. In **Form → Modify → Edit Form**, select T-Spline vertices, edges or faces.

- Drag an arrow to translate, an arc to rotate or a scale handle to resize. **World Space** uses fixed axes. **Selection Space** follows the selection.

- **⌥+drag** (**Alt+drag** on Windows) on a face or boundary edge extrudes new geometry. A plain drag moves the existing cage. Add **⌘** (Windows **Ctrl**) to preserve creases while extruding.

![One T-Spline in three display modes](./assets/controls.svg)

- Under **Utilities → Display Mode** use **Box** for cage spacing, **Control Frame** for the overlay and **Smooth** for the limit surface. Select a body first when several are present.

- Autodesk lists macOS **Control+1/2/3** (Windows **Alt+1/2/3**) for these modes. **Finish Form** returns to Design and keeps the form as a timeline feature in parametric mode.
