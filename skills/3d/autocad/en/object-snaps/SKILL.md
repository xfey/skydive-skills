---
name: autocad-object-snaps
title: "Running object snaps and one-point overrides"
description: "Control snap candidates, cycle markers and suspend the active set without losing it."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Object Snap", "OSNAP", "F3", "OS", "OSMODE", "END", "MID", "CEN", "PER", "TAN"]
sources:
  - title: "AutoCAD · OSNAP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CF5780AD-D1AB-4526-9608-83D7952749E7.htm"
  - title: "AutoCAD · OSMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-DD9B3216-A533-4D47-95D8-7585F738FD75.htm"
  - title: "AutoCAD · About Using Object Snaps"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8F5E5431-9EFB-414E-BC6D-2C65EFB2DAC3.htm"
  - title: "AutoCAD · Function Key Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD for Mac · About Using Object Snaps"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-8F5E5431-9EFB-414E-BC6D-2C65EFB2DAC3.htm"
---

# Running object snaps and one-point overrides

`OSNAP` (`OS`) → **Drafting Settings → Object Snap** sets running modes. **F3** toggles the set. On Mac right-click Object Snap on the status bar for **Settings**.

- At a point prompt hover until the marker and tooltip identify a target. **Tab** cycles candidates near the aperture. Click while the intended marker is active.

- `END` finds an endpoint, `MID` a segment midpoint and `CEN` the center of a circle or arc. Hover over its circumference to acquire the center.

![Endpoint / END · Midpoint / MID · Center / CEN](./assets/controls.svg)

- **Shift+right-click** picks one override, or type `PER` for Perpendicular, `TAN` for Tangent or `NON` for None. Running modes resume at the next point.

- `INT` needs a real intersection. **Apparent Intersection** can use a crossing seen only in projection. `NEA` accepts any nearest point and can compete with precise modes.

- `OSMODE` adds flags. Endpoint 1 + midpoint 2 + center 4 gives 7. Adding 16384 suppresses the saved modes.
