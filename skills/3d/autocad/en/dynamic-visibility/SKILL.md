---
name: autocad-dynamic-visibility
title: "Dynamic block visibility states"
description: "Store alternative geometry sets under one definition and switch them per insertion."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Visibility States", "BVSTATE", "Dynamic Blocks", "BVS", "BPARAMETER", "BEDIT", "BVHIDE", "BVSHOW", "BVMODE"]
sources:
  - title: "AutoCAD · BVSTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D99B6173-7399-40D0-8EDF-F271025E4C43.htm"
  - title: "AutoCAD · About Controlling the Visibility of Objects in Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B30B3B47-F93B-487E-998F-2E8C72D22CBD.htm"
  - title: "AutoCAD · BPARAMETER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD for Mac · About Controlling the Visibility of Objects in Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B30B3B47-F93B-487E-998F-2E8C72D22CBD.htm"
---

# Dynamic block visibility states

Open `BEDIT`. Add **Visibility** with `BPARAMETER` and place its grip clear of other grips. A definition supports one visibility parameter.

- `BVSTATE` (`BVS`) opens **Visibility States**. Rename the initial state, then create a second one. Start with all objects shown, hidden or matching the existing state.

- Make a state current. **Make Invisible** (`BVHIDE`) hides selected alternatives in that state. **Make Visible** (`BVSHOW`) restores them.

![Editor / all geometry · State A · State B](./assets/controls.svg)

- Choose current versus all states deliberately. Keep common geometry visible throughout. Visibility changes do not require a separate action.

- **Visibility Mode** (`BVMODE`) shows otherwise hidden objects faded while editing. It helps locate components without changing state membership.

- Save and close. Choose a state from the triangular grip on a reference. Other insertions retain their selected states.
