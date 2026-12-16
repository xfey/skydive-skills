---
name: kicad-bom-export
title: "Grouped BOM export and format presets"
description: "Export assembly quantities and purchasing fields from the schematic in CSV or TSV."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Bill of Materials", "BOM", "CSV", "Format Presets"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Generating a bill of materials"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bom-export"
  - title: "KiCad 9.0 · Schematic Editor · BOM contents"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bom_contents"
  - title: "KiCad 9.0 · Schematic Editor · BOM format"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bom_format"
  - title: "KiCad 8.0 · Schematic Editor · Generating a bill of materials"
    url: "https://docs.kicad.org/8.0/en/eeschema/eeschema.html#bom-export"
---

# Grouped BOM export and format presets

In the Schematic Editor choose **Tools → Generate Bill of Materials**. This opens the Export tab of the Symbol Fields Table in both 8.0 and 9.0.

- **Edit** the visible columns and their order. Include references, quantity, value, footprint and part number. Group by procurement identity so different parts stay separate.

- **Exclude from BOM** omits a part from the list. DNP is a separate assembly attribute. Decide whether DNP rows belong in the export using the table filters.

![Fields · Group and count · CSV output](./assets/controls.svg)

- **BOM presets** retain field visibility, grouping and sorting. Format presets control field separators, quotation and how reference ranges are written.

- **Export** previews raw output. Check fields containing commas, choose CSV or TSV and set a filename. A PCB-only BOM has fewer fields and formatting controls.
