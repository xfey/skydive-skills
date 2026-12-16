---
name: autocad-temporary-points
title: "Mid Between 2 Points, From and temporary tracking"
description: "Construct a point from unrelated snaps, a local offset or orthogonal distances."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Mid Between 2 Points", "MTP", "TRACKING", "FROM", "M2P", "MID", "TK"]
sources:
  - title: "AutoCAD · MTP (Command Modifier)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-04C9F013-46A3-430E-A085-BF254EA6B1D6.htm"
  - title: "AutoCAD · FROM (Command Modifier)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0EB8FEA1-4C14-40C6-8254-DB6693DB481C.htm"
  - title: "AutoCAD · TRACKING (Command Modifier)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C689F165-7C9E-4F09-96C3-BCA91DC4297C.htm"
  - title: "AutoCAD · Object Snap Tracking"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-6FB309A8-2696-4383-8277-950E9E2756A8.htm"
---

# Mid Between 2 Points, From and temporary tracking

At a **Specify point** prompt open **Shift+right-click** or type a modifier. Each method returns one point to the command already in progress.

- `M2P` (`MTP`) → **Mid Between 2 Points** takes two independent picks. Snap to each in turn. They can be on separate objects.

- The result averages X, Y and Z. `MID` alone finds the midpoint of an existing segment, so the two methods differ on arcs.

![Two picks / M2P · One offset / FROM · Axis steps / TK](./assets/controls.svg)

- `FROM` → snap a **Base Point** → type `@12,-5`. Only the offset point goes into the drawing command. The base does not become a vertex. FROM is unavailable during MOVE or COPY dragging.

- `TK` (`TRACKING`) temporarily turns on Ortho. Pick the first tracking point, aim along an axis, type a distance and press **Enter**. Repeat along another axis.

- Press **Enter** at the empty next-point prompt to return the last position. No construction lines remain.
