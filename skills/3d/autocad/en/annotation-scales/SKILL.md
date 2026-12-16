---
name: autocad-annotation-scales
title: "Annotative sizes, scale lists and visibility"
description: "Keep printed sizes constant and diagnose missing viewport annotations."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Annotative", "CANNOSCALE", "OBJECTSCALE", "ANNOAUTOSCALE", "ANNOALLVISIBLE"]
sources:
  - title: "AutoCAD · CANNOSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C7111BEE-76AA-481D-AC51-8600A31FA23A.htm"
  - title: "AutoCAD · OBJECTSCALE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-96A4233D-438F-467C-A259-7B249C89950E.htm"
  - title: "AutoCAD · ANNOAUTOSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-15AC894C-4B21-4543-AD86-F86C8BFAC6E6.htm"
  - title: "AutoCAD · ANNOALLVISIBLE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D8E50F6F-FB71-4A20-A3B9-7701C0518B81.htm"
  - title: "AutoCAD · About Annotation Scale"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4F448A62-A99E-4AB5-AE50-9EAAC0485283.htm"
---

# Annotative sizes, scale lists and visibility

Set **Annotation Scale** on the status bar (`CANNOSCALE`) in model space or an active layout viewport. Match the viewport scale for normal paper sizing.

- Enable **Annotative** on text or dimension styles, hatch options or block definitions. New objects get a representation for the current scale.

- With model and paper in mm, 2.5 mm paper text represents 125 units at 1:50 and 250 at 1:100. Enter paper height once.

![1:50 / 125 units · 1:100 / 250 units · Paper / 2.5 mm](./assets/controls.svg)

- `OBJECTSCALE` → select annotative objects → **Add** or **Delete** edits supported scales. Switch scale before moving a scale-specific representation by its grip.

- `ANNOALLVISIBLE=0` shows matching objects only. Set 1 to locate missing objects, then add the required scale. Visibility is saved separately for model and each layout.

- `ANNOAUTOSCALE=4` adds a new scale to all annotative objects supporting the previous scale. The default −4 suspends automatic addition while retaining that choice.
