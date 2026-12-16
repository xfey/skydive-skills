---
name: kicad-update-pcb
title: "Forward annotation and footprint relinking"
description: "Transfer net and footprint changes while preserving the identity of placed components."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Update PCB from Schematic", "Forward Annotation", "Relink", "F8"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Update PCB from Schematic (forward annotation)"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#update_pcb_from_schematic_forward_annotation"
  - title: "KiCad 9.0 · Schematic Editor · Re-linking symbols and footprints"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#re-linking"
  - title: "KiCad 9.0 · PCB Editor · Update PCB From Schematic (forward annotation)"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#forward-annotation"
---

# Forward annotation and footprint relinking

Press **F8** in either project editor for **Tools → Update PCB from Schematic**. Review the proposed changes before clicking **Update PCB**.

- **Unique identifiers** link symbols to footprints by default. Keep this mapping when annotation changes so placed parts receive their new references.

- **Re-link by reference** repairs lost associations only if both sides already agree on designators. A swapped reference can otherwise bind the wrong footprint.

![Schematic · Stable ID · PCB footprint](./assets/controls.svg)

- **Replace footprints** applies changed library assignments. The option to delete unmatched footprints is separate. Review board-only mechanical parts in the removal list.

- **Close** leaves newly added footprints attached to the cursor for placement. Changed connections appear in the ratsnest and may require rerouting.
