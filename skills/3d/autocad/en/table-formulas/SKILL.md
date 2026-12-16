---
name: autocad-table-formulas
title: "Table styles, formulas and cell references"
description: "Calculate ranges and control which cell addresses move when copied."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cell Formulas", "TABLE", "TB", "TS", "TABLESTYLE", "B3", "B4"]
sources:
  - title: "AutoCAD · TABLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-367470A6-6E6E-4181-9E53-9B0EC88F50DC.htm"
  - title: "AutoCAD · TABLESTYLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-64621CE7-B7A2-42CD-897F-67ABE475D684.htm"
  - title: "AutoCAD · About Using Formulas in Table Cells"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-505EF5BB-5347-43DA-91A6-03141A9134C8.htm"
  - title: "AutoCAD for Mac · About Using Formulas in Table Cells"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-7525DF79-61DA-4FCF-9383-7CA4D4DDF298.htm"
  - title: "AutoCAD for Mac · TABLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-367470A6-6E6E-4181-9E53-9B0EC88F50DC.htm"
---

# Table styles, formulas and cell references

`TABLE` (`TB`) (Mac **Draw → Table**) → **Start from empty table** sets rows, columns and insertion. `TABLESTYLE` (`TS`) defines title, header and data cell formatting.

- Select a cell and use **Table Cell → Formula** or double-click and type an expression beginning with `=`. Columns use letters, rows use numbers, starting at A1.

- `=B3*C3` multiplies two cells. `=SUM(D3:D6)` totals an inclusive range. A merged cell uses its upper-left address.

![Inputs / B × C · Copy / next row · SUM / D3:D4](./assets/controls.svg)

- **Sum**, **Average** and **Count** skip blanks and nonnumeric cells. Ordinary arithmetic can return `#` for those inputs. Keep unit labels out of numeric entries.

- Copying down changes `B3` to `B4`. `$B3` locks the column, `B$3` locks the row and `$B$3` fixes both. Drag the AutoFill grip to extend a sequence.
