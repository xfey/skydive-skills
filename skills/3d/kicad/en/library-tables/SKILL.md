---
name: kicad-library-tables
title: "Global and project library tables"
description: "Resolve library nicknames and keep project paths portable between workstations."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Global Libraries", "Project Specific Libraries", "sym-lib-table", "fp-lib-table"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Managing Table Entries"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#managing_table_entries"
  - title: "KiCad 9.0 · PCB Editor · Managing Table Entries"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#managing_table_entries"
  - title: "KiCad 9.0 · Project Manager · KiCad path variables"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#kicad-environment-variables"
---

# Global and project library tables

In **Preferences** choose **Manage Symbol Libraries** or **Manage Footprint Libraries**. The editors use separate `sym-lib-table` and `fp-lib-table` files.

- **Global Libraries** are available to all projects in this KiCad profile. **Project Specific Libraries** apply to the open project and take precedence for duplicate nicknames.

- **Add existing library** points to a `.kicad_sym` file for symbols or a `.pretty` directory for footprints. The latter contains individual `.kicad_mod` files.

![Global · Project · Nickname lookup](./assets/controls.svg)

- **Nickname** supplies the part before the colon in `Library:Item`. Change the path to relocate a library without breaking that identifier.

- **${KIPRJMOD}** expands to the project directory. A path such as `${KIPRJMOD}/lib/Local.pretty` travels with the project when the table and library are copied together.
