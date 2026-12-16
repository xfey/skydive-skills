---
name: autocad-burst-explode
title: "BURST and EXPLODE on attributed blocks"
description: "Retain displayed attribute values as text or recover definition objects."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Explode Attributes to Text", "BURST", "X", "EXPLODE", "EATTEDIT", "BEDIT"]
sources:
  - title: "AutoCAD · BURST (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8B576DFE-377C-408C-B6BE-672EE46AEED2.htm"
  - title: "AutoCAD · EXPLODE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E98BCEF4-DED6-48A6-87EB-10FE87188083.htm"
  - title: "AutoCAD for Mac · BURST (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0FD823D5-9AB8-4CE6-99D5-F75DED7B7C59.htm"
  - title: "AutoCAD for Mac · EXPLODE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B38FD713-AD2F-4D9E-AD68-60E3F7E32D88.htm"
---

# BURST and EXPLODE on attributed blocks

`EXPLODE` (`X`) at **Home → Modify → Explode** breaks a block reference into components. The shared definition and other references remain.

- Ordinary explosion loses assigned attribute values and restores attribute definitions. A tag can appear where the instance’s value used to be.

- `BURST` (**Express Tools → Explode Attributes to Text** on Mac under **Tools**) converts attribute values to text objects during explosion.

![Reference / ID = 07 · EXPLODE / tag · BURST / text](./assets/controls.svg)

- Converted text uses the original attribute definition’s layer and style. On Windows other components take the block’s layer under BURST.

- Neither result supports `EATTEDIT` on the former reference. Use `BEDIT` for geometry changes that must keep all references linked.

- Check **Allow exploding** in the block definition if ordinary explosion fails. Nested blocks may remain after one level.
