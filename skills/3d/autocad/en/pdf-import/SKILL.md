---
name: autocad-pdf-import
title: "PDF geometry and SHX text recognition"
description: "Convert page vectors and recover stroke-based text as editable MTEXT."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["SHX Text", "PDFIMPORT", "PDFSHXTEXT", "TXT2MTXT"]
sources:
  - title: "AutoCAD · PDFIMPORT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-02D97F82-47EC-4EE8-9429-E9CF6198EF34.htm"
  - title: "AutoCAD · PDFSHXTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A0F80ABD-0F1C-47FB-B7E3-E4C699DAEE83.htm"
  - title: "AutoCAD · TXT2MTXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1E68C8B2-520F-4084-BD20-51DC4A32A7E5.htm"
  - title: "AutoCAD for Mac · PDFIMPORT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-69BFD177-438C-446C-AAFB-0754B71FBB72.htm"
  - title: "AutoCAD for Mac · PDFSHXTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E9B1E2DE-6623-46FD-9B5A-E32B70F7CD75.htm"
---

# PDF geometry and SHX text recognition

`PDFIMPORT` at **Insert → Import → PDF Import** accepts a **File** or an attached underlay. For an underlay select a region and choose Keep, Detach or Unload afterward.

- Pick a page and enable the needed vector geometry, solid fills, TrueType text and raster images. Scans stay raster. Dimensions may arrive as separate strokes and labels.

- Choose PDF layers, object-type layers or the current layer. **Join line and arc segments** reduces fragments. Leave **Import as block** off for immediate object editing.

![SHX / strokes · Match / glyphs · MTEXT / editable](./assets/controls.svg)

- `PDFSHXTEXT` (Mac **Drafting → Text → Recognize SHX Text**) matches imported strokes to selected SHX fonts. Use **Settings** to prioritize likely fonts and adjust the recognition threshold.

- Select only text strokes. Highlighted matches become MTEXT. Asian big fonts are unsupported. Check ambiguous characters, then use `TXT2MTXT` to combine lines.
