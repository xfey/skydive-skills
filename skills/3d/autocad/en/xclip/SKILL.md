---
name: autocad-xclip
title: "XCLIP boundaries and inverted masks"
description: "Hide either side of a reference boundary and control the printed frame."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Invert Clip", "XCLIP", "XC", "XCLIPFRAME", "FRAME"]
sources:
  - title: "AutoCAD · XCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-104EDB9F-F025-4F67-B5C9-B3F174CFE2F3.htm"
  - title: "AutoCAD · XCLIPFRAME (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-DA921BBF-A545-4144-A63D-D866772C3759.htm"
  - title: "AutoCAD · About Clipping External References and Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-58C43BAA-B13F-479F-BA00-932BB75AD2C6.htm"
  - title: "AutoCAD for Mac · XCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-104EDB9F-F025-4F67-B5C9-B3F174CFE2F3.htm"
---

# XCLIP boundaries and inverted masks

`XCLIP` (`XC`) → select a DWG xref or block reference → **Enter → New boundary**. The mask belongs to that insertion and leaves source geometry intact.

- Choose **Rectangular** for opposite corners or **Polygonal** for three or more points. **Select polyline** accepts straight, non-self-intersecting segments.

- The usual clip shows the inside. **Invert Clip** or the boundary arrow grip swaps inside and outside. Drag vertex grips to reshape the mask.

![Off · Inside · Inverted](./assets/controls.svg)

- **Off** shows the entire reference while retaining the boundary. **On** reinstates it. **Delete** clears it for replacement.

- `XCLIPFRAME` uses 0 hidden, 1 visible and plotted, 2 visible without plotting. Set it after `FRAME` because that global variable can override frame settings.
