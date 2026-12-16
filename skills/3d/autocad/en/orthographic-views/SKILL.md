---
name: autocad-orthographic-views
title: "Flatshot blocks and projected drawing views"
description: "Generate a fixed 2D projection or a family of model-derived layout views."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Projected View", "FLATSHOT", "FSHOT", "VIEWBASE", "VIEWPROJ", "VIEWEDIT"]
sources:
  - title: "AutoCAD · FLATSHOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-746F10D2-7CFD-412D-B51F-33574C773B95.htm"
  - title: "AutoCAD · VIEWBASE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E0F79E2F-8838-4470-B8D0-8626343A22D2.htm"
  - title: "AutoCAD · VIEWPROJ (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-DC444927-6392-4F3C-88FC-33BBDF9AC464.htm"
  - title: "AutoCAD · VIEWEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3DAE7BC9-8F39-484F-B0F8-C039510E4F22.htm"
  - title: "AutoCAD for Mac · FLATSHOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-746F10D2-7CFD-412D-B51F-33574C773B95.htm"
---

# Flatshot blocks and projected drawing views

`FLATSHOT` (`FSHOT`) on both platforms projects visible 3D solids, surfaces and meshes along the current viewing direction. Choose a parallel front, top or side view for an orthographic result.

- Set foreground and obscured line colors and linetypes in **Flatshot**. Show hidden edges dashed or suppress them. Insert the result as a block on the current UCS XY plane.

- The block is a snapshot. After a model edit rerun `FLATSHOT` and replace the existing block to renew the projection.

![Model / parallel · FLATSHOT / block · VIEWBASE + VIEWPROJ](./assets/controls.svg)

- Windows **Layout → Create View → Base → From Model Space** runs `VIEWBASE`. Choose model objects, orientation, scale and hidden lines, then place the base view on a layout.

- `VIEWPROJ` → pick parent → drag sideways or vertically for aligned views, diagonally for isometric. Click to place each and press **Enter**. Use `VIEWEDIT` for view properties.
