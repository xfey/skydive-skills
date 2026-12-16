---
name: autocad-viewport-boundaries
title: "Rectangular, polygonal and clipped viewports"
description: "Create a shaped layout window or replace the boundary of an existing view."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layout Viewports", "MVIEW", "MV", "VPCLIP"]
sources:
  - title: "AutoCAD · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD · VPCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D5FD4D1A-5785-4A8E-B0D1-D12079C0A4FF.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
  - title: "AutoCAD for Mac · VPCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D5FD4D1A-5785-4A8E-B0D1-D12079C0A4FF.htm"
---

# Rectangular, polygonal and clipped viewports

In layout paper space run `MVIEW` (`MV`) or **Layout → Layout Viewports → Rectangular** on Windows. Two opposite corners establish the frame.

- **Polygonal** follows successive line or arc segments. Use **Close** to finish. **Object** converts a closed paper-space object such as a circle or polyline.

- `VPCLIP` → select a viewport → pick a closed clipping object or choose **Polygonal**. The new outline replaces the previous clip while retaining viewport properties.

![Two corners · Object / circle · VPCLIP / polygon](./assets/controls.svg)

- A nonrectangular viewport has an associated boundary object. Select its grips to reshape it. Select the viewport itself for scale and display locking.

- `VPCLIP` → **Delete** restores the rectangular viewport. Place frame objects on a nonplotting layer to keep model content visible on the sheet without a printed outline.
