---
name: kicad-manufacturing-data
title: "IPC-2581 and ODB++ manufacturing data"
description: "Package fabrication and assembly information using structured exchange formats."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "IPC-2581", "ODB++", "BOM Mapping", "Fabrication Outputs"]
sources:
  - title: "KiCad 9.0 · PCB Editor · IPC-2581 files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#ipc-2581-export"
  - title: "KiCad 9.0 · PCB Editor · ODB++ files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#odb-export"
---

# IPC-2581 and ODB++ manufacturing data

In **File → Fabrication Outputs** choose the IPC-2581 or ODB++ exporter supported by the receiving CAM system. Both carry layer, drill and placement data.

- **IPC-2581** writes XML. Select revision B or C, units and decimal precision. ZIP compression wraps the XML for transfer.

- **BOM mapping** connects internal ID, manufacturer and part number columns to footprint fields. Update board fields from the schematic before mapping them.

![Fabrication data · Field mapping · Exchange package](./assets/controls.svg)

- **ODB++** in KiCad 9 produces a directory database. Choose an uncompressed folder, ZIP or TGZ according to the importer’s requirements.

- **Precision** counts decimal places in the selected unit. Keep the complete directory tree together when transferring uncompressed ODB++ output.
