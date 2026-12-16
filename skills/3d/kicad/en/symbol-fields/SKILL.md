---
name: kicad-symbol-fields
title: "Bulk symbol fields and grouped edits"
description: "Edit attributes in a spreadsheet while controlling which symbols share each change."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Symbol Fields Table", "Group By", "Virtual Fields", "DNP"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Symbol Fields Table"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#symbol-fields-table"
  - title: "KiCad 9.0 · Schematic Editor · Virtual fields"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#symbol-fields-table-virtual-fields"
  - title: "KiCad 9.0 · Schematic Editor · Tricks to simplify filling fields"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#tricks_to_simplify_filling_fields"
---

# Bulk symbol fields and grouped edits

Open **Tools → Edit Symbol Fields** in the Schematic Editor. The left pane configures columns in the **Symbol Fields Table**.

- **Show** controls visible fields. Changing a column heading changes its exported label while preserving the underlying field name.

- **Group By** matches all checked keys. Group on both value and footprint to separate equal values in different packages.

![Fields · Group by keys · Expand a group](./assets/controls.svg)

- **Grouped rows** propagate edits to all members. Expand a row before changing a single part. Paste rectangular cell ranges to fill multiple fields.

- **Virtual fields** such as `${DNP}` expose attribute checkboxes. Apply changes to the schematic. Export uses the current table layout.
