---
name: autocad-layout-spaces
title: "Model space, paper space and layout viewports"
description: "Place a paper sheet around independent live views of full-size geometry."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Paper Space", "LAYOUT", "LO", "MV", "MS", "PS", "MSPACE", "PSPACE", "MVIEW"]
sources:
  - title: "AutoCAD · LAYOUT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BCE3AD90-9DE0-488C-9CA4-5FDB9401DCE0.htm"
  - title: "AutoCAD · MSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4FFCC0F6-ACA4-4C14-90BA-15A04E5ECA80.htm"
  - title: "AutoCAD · PSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-38E17265-2CF0-4A9F-8DF5-BC6A317C3683.htm"
  - title: "AutoCAD · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
---

# Model space, paper space and layout viewports

Draw at full size on **Model**. Select a named layout or use `LAYOUT` (`LO`) → **New**. Each layout has its own paper space and page setup.

- In paper space place sheet graphics at plotted size. `MVIEW` (`MV`) creates windows onto the same model. Mac users can right-click in a layout → **New Viewport**.

- Double-click inside a viewport or run `MSPACE` (`MS`) to work through it. Its border thickens. Zoom and pan affect that view when unlocked.

![Model / 1:1 · Paper / two views · Active / MSPACE](./assets/controls.svg)

- Model edits appear in every viewport that displays the objects. Each viewport can keep an independent direction, magnification and layer overrides.

- Double-click outside or use `PSPACE` (`PS`) to edit paper objects and viewport boundaries. Deleting a viewport removes that view while preserving the model.
