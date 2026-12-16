---
name: autocad-lookup-tables
title: "Lookup actions and reverse lookup"
description: "Map dynamic properties to named rows or let a grip assign a complete row."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Reverse Lookup", "BLOOKUPTABLE", "Dynamic Blocks", "BTABLE", "BPARAMETER", "BEDIT", "BACTIONBARMODE"]
sources:
  - title: "AutoCAD · BLOOKUPTABLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C894797E-3FC5-42AB-8C62-2971B68E6EB4.htm"
  - title: "AutoCAD · About Lookup Actions"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-AA47163A-9ECC-49FE-92DB-AB05D2691E1C.htm"
  - title: "AutoCAD · BTABLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CA2F55B9-5EE2-44FF-A3FD-673B84602BC2.htm"
  - title: "AutoCAD · BPARAMETER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
---

# Lookup actions and reverse lookup

In Windows `BEDIT` add **Lookup** via `BPARAMETER`. Associate a **Lookup** action to open **Property Lookup Table**.

- **Add Properties** places existing distances, angles, flip states or visibility values in input columns. Put the return label in the lookup column.

- Each row maps an input combination to a result. A nonmatching combination returns the **Unmatched** value, normally **Custom**.

![Input → label · Reverse / select B](./assets/controls.svg)

- Run **Audit** for empty cells and conflicts. Use unique rows and unambiguous labels, then enable **Allow Reverse Lookup** in the lookup column.

- A grip choice now assigns the row’s inputs. To edit, double-click the lookup action. `BLOOKUPTABLE` is disabled with `BACTIONBARMODE=1`.

- Use `BTABLE` for a **Block Properties Table** with constraint parameters. Mac’s action tools omit Lookup authoring. Edit the lookup table in Windows.
