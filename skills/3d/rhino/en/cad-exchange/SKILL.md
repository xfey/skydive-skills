---
name: rhino-cad-exchange
title: "3DM copies and STEP or IGES exchange"
description: "Preserve native document data or configure CAD transfer units, trims and schema."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SaveAs", "SaveACopy", "Export", "StepUnitsAndTolerance", "3DM", "STEP", "IGES"]
sources:
  - title: "McNeel · Rhino 8 · Save"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/save.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/export.htm"
  - title: "McNeel · Rhino 8 · STEP (.stp; .step) import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/step_stp_import_export.htm"
  - title: "McNeel · Rhino 8 · Initial Graphics Exchange Specifications (.iges) import/export"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/fileio/iges_iges_import_export.htm"
---

# 3DM copies and STEP or IGES exchange

**File → Save As** (`_SaveAs`) switches the active file. Rhino 8 **Save a Copy** (`_SaveACopy`) keeps working in the original. **Export Selected** (`_Export`) writes a subset.

- Use **3DM** to retain layers, definitions and views. **Save small** omits cached render and analysis meshes that can be regenerated. Include **Save textures** for external bitmaps.

- For **STEP** select the receiving system’s schema, such as AP214 or AP242. **Export parameter space curves** includes 2D trims for readers that use them. **Split closed surfaces** can accommodate seam-sensitive importers.

![3DM copies and STEP or IGES exchange · 3DM / STEP / IGES](./assets/controls.svg)

- Before importing, `_StepUnitsAndTolerance` reads a STEP file’s units and tolerance. In STP import options **Join surfaces** can be limited by face count.

- For **IGES** pick a destination-specific **IGES type**, check **IGES Units** and use detailed options for tolerance and curve degree limits. A surface-based transfer may require rejoining faces.
