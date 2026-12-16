---
name: autocad-block-attributes
title: "Attribute definitions, instance values and sync"
description: "Keep tags, prompts, default values and per-reference edits separate."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Attribute Definition", "ATTDEF", "ATT", "EATTEDIT", "BATTMAN", "ATTSYNC", "BLOCK", "ATTDIA", "BEDIT"]
sources:
  - title: "AutoCAD · ATTDEF (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-19B6B720-B40B-42B6-A521-888C1A383F34.htm"
  - title: "AutoCAD · Attribute Definition Dialog Box"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-92A7CE9D-2E1C-415E-A1BF-5CB35D5E2D38.htm"
  - title: "AutoCAD · EATTEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5878AFFC-100D-4D6E-BFA2-A08BF68A11B1.htm"
  - title: "AutoCAD · BATTMAN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-40613EEB-3049-4B39-AD1D-457146EEE0CB.htm"
  - title: "AutoCAD · ATTSYNC (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-56B14079-250B-4C99-AB3D-F95BA1C32AB7.htm"
---

# Attribute definitions, instance values and sync

`ATTDEF` (`ATT`) opens **Attribute Definition** (Mac **Draw → Block → Define Attributes**). Set a unique **Tag** without spaces, a **Prompt** and a **Default**.

- **Invisible** retains data without displaying it. **Constant** fixes the value. **Preset** accepts the default at command-line insertion (`ATTDIA=0`). Lock position for dynamic actions.

- Place the definition and include it in the `BLOCK` selection. Insertions with editable attributes can store different values under the same tag.

![Tag / ID · Instance / 07 · Instance / 08](./assets/controls.svg)

- `EATTEDIT` → pick a reference. **Enhanced Attribute Editor** changes that instance’s value, text options or properties.

- `BATTMAN` (**Block Attribute Manager**) edits definitions, reorders prompts and synchronizes references. Changing a default alone leaves assigned values intact.

- After redefining with `BEDIT`, `ATTSYNC` → **Name** or **Select** updates existing references. Matching values survive, but local formatting and extended data can be removed.
