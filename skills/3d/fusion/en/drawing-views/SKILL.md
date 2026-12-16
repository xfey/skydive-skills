---
name: fusion-drawing-views
title: "Base, projected, section and detail drawing views"
description: "Place parent and derived views, define a cutting line and enlarge a bounded detail."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Base View", "Projected View", "Section View", "Detail View"]
sources:
  - title: "Autodesk Fusion · Create a base view"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/GUID-CB93FAA6-F363-4F61-A292-F06510F16ADC.htm"
  - title: "Autodesk Fusion · Create projected views"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/GUID-CD46E4F6-88EB-4C89-8A32-87B71F210D69.htm"
  - title: "Autodesk Fusion · Create a section view"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/GUID-02A9A02A-B020-4BC3-A818-88BE5DFA6491.htm"
  - title: "Autodesk Fusion · Create a detail view"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/GUID-D80AF4A8-CC80-4882-B3A0-23258196484B.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Base, projected, section and detail drawing views

**Drawing → Create → Base View** establishes the model reference, **Orientation**, **Style** and **Scale** for a family of views.

- Set visible or hidden edges before placement. Tangent edge visibility controls how rounded transitions appear. Double-click the placed view to edit its settings.

- **P** invokes **Projected View**. Pick the parent and move horizontally or vertically for principal views, diagonally for isometric views. Click each position and press **Enter** to finish.

![Views derived from a parent](./assets/controls.svg)

- **Create → Section View** uses a cutting line on the parent. Add intermediate clicks for an offset cut, then **Enter**. **Shift** toggles alignment during placement.

- **Create → Detail View** takes a center and boundary radius. Place the enlargement and increase **Scale**. **From Parent** inherits the parent style.
