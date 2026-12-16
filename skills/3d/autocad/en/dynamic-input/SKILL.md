---
name: autocad-dynamic-input
title: "Dynamic Input and coordinate prefixes"
description: "Enter absolute points, displacements and polar steps at the cursor or command line."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Dynamic Input", "DYNMODE", "DS", "DYNPICOORDS", "DSETTINGS", "F12", "@dx,dy", "@dist<angle"]
sources:
  - title: "AutoCAD · DYNMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1ED138FF-2679-45C4-9C2C-332A821C9D12.htm"
  - title: "AutoCAD · DYNPICOORDS (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-87D649DF-8474-4F55-806E-604906030B36.htm"
  - title: "AutoCAD · Coordinate Entry with Dynamic Input"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-683349C0-E5C2-4E16-8846-5523E71172A9.htm"
  - title: "AutoCAD · Function Key Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD for Mac · DSETTINGS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-22D029BC-354B-4D7D-B800-B5308C377D6C.htm"
---

# Dynamic Input and coordinate prefixes

**F12** toggles Dynamic Input. Open `DSETTINGS` (`DS`) → **Dynamic Input** (Mac **Tools → Drafting Settings**). Use **Fn** with function keys when macOS reserves them.

- At the command line `30,20` means X=30, Y=20 from the current UCS origin. Add a third coordinate for Z. The first point normally uses absolute coordinates.

- After the first point, pointer input defaults to relative. In the tooltip use `#30,20` to force absolute. `DYNPICOORDS` selects relative (0) or absolute (1) pointer defaults.

![Absolute / #30,20 · Relative / @30,20 · Polar / @20<90](./assets/controls.svg)

- `@dx,dy` offsets the last point. From `10,10`, enter `@30,20` to reach `40,30`. Negative components reverse direction.

- `@dist<angle` gives a relative polar step. With default angles `@20<90` goes up 20. In dimensional input type a distance, press **Tab**, then enter the angle.

- `DYNMODE` combines pointer (1) and dimensional (2) input as 3. A negative value suspends the stored combination. Zero clears both.
