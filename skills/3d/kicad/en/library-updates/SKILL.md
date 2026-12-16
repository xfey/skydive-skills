---
name: kicad-library-updates
title: "Comparing and refreshing placed library items"
description: "Control which library changes overwrite local symbol and footprint edits."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Update Symbols from Library", "Update Footprints from Library", "Compare Footprint"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Updating and exchanging symbols"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#updating-and-exchanging-symbols"
  - title: "KiCad 9.0 · PCB Editor · Updating and exchanging footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#updating-and-exchanging-footprints"
  - title: "KiCad 9.0 · PCB Editor · Comparing footprints between board and library"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#comparing-footprints"
---

# Comparing and refreshing placed library items

Placed items store local copies. In the PCB Editor select a footprint and use **Inspect → Compare Footprint with Library** to examine differences.

- **Tools → Update Footprints from Library** refreshes the current library identifier. Narrow the scope to selected footprints or matching references.

- **Reset options** govern text positions, attributes and 3D models. Leave overrides out of the reset when they record intentional board changes.

![Library copy · Compare · Board instance](./assets/controls.svg)

- **Tools → Update Symbols from Library** in the Schematic Editor similarly lets you choose which fields to refresh. Review custom values before applying.

- **Change** selects a different part identifier. After changing pin or pad geometry, inspect wire endpoints and rerun the applicable electrical or board checks.
