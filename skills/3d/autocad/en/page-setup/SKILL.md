---
name: autocad-page-setup
title: "Named page setups and Plot settings"
description: "Store device, media, area and scale settings and reuse them across layouts."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Page Setup Manager", "PAGESETUP", "PLOT"]
sources:
  - title: "AutoCAD · PAGESETUP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F5AFE4EB-9A1D-4938-AE4F-F37FD5587DE3.htm"
  - title: "AutoCAD · PLOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-89A23BE8-5844-49F1-A7AB-1DBCF2D75A4F.htm"
  - title: "AutoCAD · About Setting the Plot Scale"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-89604826-0B55-4994-8214-1CA93FA66985.htm"
  - title: "AutoCAD for Mac · PAGESETUP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-F5AFE4EB-9A1D-4938-AE4F-F37FD5587DE3.htm"
  - title: "AutoCAD for Mac · PLOT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-89A23BE8-5844-49F1-A7AB-1DBCF2D75A4F.htm"
---

# Named page setups and Plot settings

`PAGESETUP` opens **Page Setup Manager** from a layout tab’s shortcut menu (Mac **File → Page Setup Manager**). **New** creates a named setup based on existing settings.

- Choose a printer or PDF device first. Select supported paper size and orientation. The printable area depends on the device’s margins.

- For a prepared paper sheet use **Plot area → Layout** at **1:1**. Model scale belongs to each viewport. For model output choose **Window** or **Extents** and an explicit scale.

![Paper margins · Layout / 1:1 · Window / fitted](./assets/controls.svg)

- **Fit to paper** varies scale with the printable area. Disable it for measured output. Assign the appropriate plot style table and lineweight options.

- **Set Current** applies the setup to the layout. `PLOT` (**⌘P** Mac, **Ctrl+P** Windows) → **Preview** shows actual clipping, orientation and styles before output.
