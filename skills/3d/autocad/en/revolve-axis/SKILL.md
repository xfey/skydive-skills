---
name: autocad-revolve-axis
title: "Revolve axes and angular extent"
description: "Sweep a profile about a directed axis to form a partial or full revolution."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Axis of Revolution", "REVOLVE", "REV", "DELOBJ"]
sources:
  - title: "AutoCAD · REVOLVE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6FF936FD-99BA-432A-A43B-4573FD924AF3.htm"
  - title: "AutoCAD · DELOBJ (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CB64587F-611E-441E-AB07-14B415BF535F.htm"
  - title: "AutoCAD for Mac · REVOLVE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-6FF936FD-99BA-432A-A43B-4573FD924AF3.htm"
---

# Revolve axes and angular extent

`REVOLVE` (`REV`, Mac **Draw → 3D Modeling → Revolve**) → select a profile → **Enter**. Join connected segments first for a single contour.

- **Mode** selects solid or surface for a closed profile. Open curves make surfaces. For a solid keep the profile on one side of the axis to avoid self-intersection.

- Specify axis start and end, choose **Object** for an existing linear axis or use X, Y or Z of the current UCS. Point order defines positive axis direction.

![Profile + axis · 90° / quarter · 360° / full](./assets/controls.svg)

- Enter 360 for a full turn or a smaller sweep such as 90 for a quarter. Positive rotation follows the right-hand rule about the directed axis.

- **Reverse** or a negative angle changes sweep direction. For a partial revolution the two results occupy opposite sides of the starting profile.
