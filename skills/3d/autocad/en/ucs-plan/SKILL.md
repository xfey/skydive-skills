---
name: autocad-ucs-plan
title: "UCS axes, named planes and plan views"
description: "Orient the drawing plane independently of the camera and save it per viewport."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["User Coordinate System", "UCS", "PLAN", "UCSFOLLOW", "UCSVP"]
sources:
  - title: "AutoCAD · UCS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
  - title: "AutoCAD · PLAN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3779DF52-AA24-47D2-B72C-018D4A9011DD.htm"
  - title: "AutoCAD · UCSFOLLOW (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C07B8F08-8854-4A84-94A6-98C5B9A2522A.htm"
  - title: "AutoCAD · UCSVP (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F71044DB-48DE-4D02-89E4-B1C2BC4C64A0.htm"
  - title: "AutoCAD for Mac · UCS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
---

# UCS axes, named planes and plan views

`UCS` sets the user coordinate system. Its XY plane controls 2D input and its positive Z sets the rotation axis. Existing objects stay in world coordinates.

- Pick a new origin, a point on positive X and a point on the positive Y side of the XY plane. Press **Enter** after the origin to keep parallel axes.

- **Object** derives axes from picked geometry. **Face** aligns to a solid face. **Z** rotates the current axes in their own plane.

![World axes · UCS / Object · PLAN / Current](./assets/controls.svg)

- `UCS` → **Named → Save** records the frame. **Previous** steps back. **World** restores the WCS.

- `PLAN` → **Current UCS** looks down the new Z axis. `PLAN` → **World** resets the view independently. To reset both run `UCS` → `W`, then `PLAN` → `W`.

- `UCSFOLLOW=1` regenerates a plan on UCS changes in that model viewport. Zero keeps the view. `UCSVP=1` stores a separate UCS with the viewport.
