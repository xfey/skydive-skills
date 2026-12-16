---
name: autocad-batch-publish
title: "Publish a multi-sheet PDF and reuse the sheet list"
description: "Choose layout order, page overrides and single-file output for repeat publishing."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Multi-sheet PDF", "PUBLISH", "PDF", "DSD"]
sources:
  - title: "AutoCAD · PUBLISH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EE9F55FF-D253-4AEC-B95B-69DA4EBE90E8.htm"
  - title: "AutoCAD · PDF Publish Options Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D51537B5-2F74-47F5-A9AE-046406895417.htm"
  - title: "AutoCAD · About Publishing, Transmitting, and Archiving Sheet Sets"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1D4AE986-169F-4783-A6B2-18F2C924A1B9.htm"
  - title: "AutoCAD for Mac · PUBLISH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-BBBA8D8F-7C3C-4A8D-A581-9223D9615AF0.htm"
  - title: "AutoCAD for Mac · About Publishing Sheet Sets"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-082097E3-A53F-4B56-8732-20EB38E1F3D1.htm"
---

# Publish a multi-sheet PDF and reuse the sheet list

`PUBLISH` opens **Batch Plot** under Windows **Output → Plot** or Mac **File → Batch Publish**. Add drawing layouts and remove unwanted Model entries.

- Reorder sheets before output. Each row uses its layout settings unless you select a compatible named override in **Page Setup**.

- Choose **Publish to → PDF**. In Windows **Publish Options** enable **Multi-sheet file** and set output folder and file name. Clearing it produces a PDF per sheet.

![Layouts / 3 · DSD / reorder · One PDF / 3 pages](./assets/controls.svg)

- Choose whether to include layers, bookmarks and hyperlinks where supported. Vector and raster quality affect different parts of the PDF.

- Save the sheet list as `.dsd`. `+PUBLISH` reopens a drawing set description with sheet order and settings. **Publish** runs the queued sheets.
