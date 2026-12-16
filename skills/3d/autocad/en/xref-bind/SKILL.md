---
name: autocad-xref-bind
title: "Bind versus Insert for xref names"
description: "Embed a DWG while preserving or merging dependent names."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Bind", "XREF", "XR", "ZIP", "ETRANSMIT"]
sources:
  - title: "AutoCAD · XREF (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7DD70C3C-B8AD-40F1-8A69-5D1EECEAB013.htm"
  - title: "AutoCAD · About Archiving Drawings with Xrefs (Binding)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1BC15FC3-D900-4293-B210-BFC3B9C088BC.htm"
  - title: "AutoCAD · Bind Xrefs/DGN Underlays Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E3039A04-4524-462B-AA27-E5F7DE8C4E9E.htm"
  - title: "AutoCAD for Mac · About Archiving Drawings with Xrefs (Binding)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1BC15FC3-D900-4293-B210-BFC3B9C088BC.htm"
---

# Bind versus Insert for xref names

In `XREF` (`XR`, Mac **⌘7**) select a resolved DWG reference and choose **Bind**. Both dialog choices turn the reference into a local block.

- A dependent layer is qualified by its reference, as in `A|Grid`. Its name can coexist with a host layer named `Grid`.

- **Bind** changes the separator to a numbered prefix such as `A$0$Grid`. Separate definitions retain distinct properties.

![Linked names · Bind / separate · Insert / merge](./assets/controls.svg)

- **Insert** strips the qualifier. A matching host definition wins, so ByLayer colors, linetypes or named styles may change appearance.

- The embedded block no longer reloads from its source. To retain a live relationship distribute the host and references together using `ETRANSMIT` (`ZIP`).
