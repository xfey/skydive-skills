---
name: autocad-transmittal
title: "eTransmit dependencies and portable paths"
description: "Package linked DWGs, images, plot tables and required fonts together."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Transmittal Setup", "ETRANSMIT", "ZIP", "XREF"]
sources:
  - title: "AutoCAD · ETRANSMIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-413A58AD-C86F-432F-A4AC-A2737237001A.htm"
  - title: "AutoCAD · Modify Transmittal Setup Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9A2F96E5-34D1-4504-A5F3-54BCD410041D.htm"
  - title: "AutoCAD · Package Drawings for Transmittal"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-DD451786-5D5A-42A5-92D5-943CE9D66016.htm"
  - title: "AutoCAD for Mac · ETRANSMIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-413A58AD-C86F-432F-A4AC-A2737237001A.htm"
---

# eTransmit dependencies and portable paths

`ETRANSMIT` (`ZIP`) opens **Create Transmittal** on Windows. Mac **File → Package Drawing** opens the packaging dialog. Save the host before gathering dependencies.

- Expand the file tree. Check nested DWG references, raster images, PDF underlays and the CTB or STB actually used by each page setup. Resolve missing paths in `XREF`.

- Windows **Transmittal Setups → Modify** selects ZIP or folder output. An organized folder structure maintains relative links. Flattening into one folder risks duplicate filenames.

![DWG + xrefs · Images + CTB + SHX · ZIP / relative paths](./assets/controls.svg)

- Enable **Include Fonts** as appropriate and check required SHX files in the report. Use **Add File** for missing distributable resources. Include unloaded references if needed.

- Leave **Bind external references** clear for reloadable DWGs. Binding embeds definitions. Review the report for unresolved entries before creating the package.
