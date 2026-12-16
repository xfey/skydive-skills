---
name: autocad-pdf-underlay
title: "PDF underlays, snapping and calibration"
description: "Reference a page, snap to vector features and calibrate from a known span."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["PDF Underlay", "PDFATTACH", "DI", "PDFOSNAP", "UOSNAP", "PDFCLIP", "XREF", "DIST", "SCALE", "PDFIMPORT"]
sources:
  - title: "AutoCAD · PDFATTACH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-77D6192C-925B-46A3-8717-240702ED5715.htm"
  - title: "AutoCAD · PDFOSNAP (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9E9F06D1-115B-4966-ABE8-F129AFDB36FB.htm"
  - title: "AutoCAD · UOSNAP (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4D95FB38-58B7-4F32-9F29-FC7EA49EB4E2.htm"
  - title: "AutoCAD · PDFCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-FA342EAF-0D4D-4DA2-81D7-5DCA8DF552EC.htm"
  - title: "AutoCAD for Mac · Use Object Snaps With PDF Underlays"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E7ADBEA-2C9C-44F5-B101-09A54786AFC9.htm"
---

# PDF underlays, snapping and calibration

`PDFATTACH` (Mac **Insert → PDF Underlay**) links a file. Select a page, path type, insertion point, scale and rotation. Manage reloads with `XREF`.

- Enable object snaps (**F3**) and `PDFOSNAP=1`. `UOSNAP` sets underlay snapping across file types, so check the PDF setting after changing it.

- Endpoints and intersections require usable vector geometry. Scanned pixels supply no precise snap points. PDF coordinates may have rounding error.

![Vector / snap · Raster / pixels · Reference / × 2](./assets/controls.svg)

- Measure a known span with `DIST` (`DI`). For a mismatch use `SCALE` → select underlay → base point → **Reference** → pick span → type true length.

- `PDFCLIP` limits page display. Adjust fade and contrast on the underlay. Use `PDFIMPORT` when individual DWG objects are required.
