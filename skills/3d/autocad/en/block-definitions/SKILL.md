---
name: autocad-block-definitions
title: "Block definitions, insertion and Write Block"
description: "Choose a reusable base point and distinguish local definitions from external DWG files."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Write Block", "BLOCK", "B", "I", "W", "WBLOCK", "INSERT"]
sources:
  - title: "AutoCAD · BLOCK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B03434BE-0F68-4E31-BA8D-640EEC1D7FC9.htm"
  - title: "AutoCAD · WBLOCK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-297ED4C5-DADC-4C3B-B4FA-94C56A04721B.htm"
  - title: "AutoCAD · INSERT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B840AB4A-91E2-4FEC-900A-33E40D1E1925.htm"
  - title: "AutoCAD · About Block Units and Insertion Scale"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6C46049D-8636-442D-8BAC-CF4FD515FDC0.htm"
  - title: "AutoCAD for Mac · BLOCK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C638FC08-E63A-41DE-A204-558CC2E58DE5.htm"
---

# Block definitions, insertion and Write Block

`BLOCK` (`B`) opens **Block Definition** via **Home → Block → Create** (Mac **Draw → Block → Make**). Name the definition inside the current DWG.

- **Pick point** sets the insertion anchor. **Select objects** gathers components, including any attribute definitions. Set block units before reusing across drawings.

- **Retain** leaves independent source objects. **Convert to block** places a reference in their place. **Delete** keeps only the definition.

![Definition / B · References / I · DWG / W](./assets/controls.svg)

- `INSERT` (`I`) uses the Blocks palette (Mac **⌘2**). Specify insertion point, scale and angle. References share geometry but keep individual transforms.

- `WBLOCK` (`W`) writes an existing **Block**, **Entire drawing** or selected **Objects** to a DWG. For Objects specify the exported base point and units.

- Inserting that DWG copies its definition into the host. Later file edits require redefinition. Use an xref when reloadable linkage matters.
