---
name: kicad-design-blocks
title: "Schematic design block libraries and insertion"
description: "Save a reusable selection and choose between inline copies and sheet placement in KiCad 9."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Design Blocks", "Block Libraries", "Place as Sheet", "Shift+B"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Schematic design blocks"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#schematic-design-blocks"
  - title: "KiCad 9.0 · Schematic Editor · Using design blocks in a schematic"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#using_design_blocks_in_a_schematic"
  - title: "KiCad 9.0 · Schematic Editor · Saving and managing design blocks"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#saving_and_managing_design_blocks"
---

# Schematic design block libraries and insertion

In the Schematic Editor open **View → Panels → Design Blocks**. Use **Preferences → Manage Design Block Libraries** to register a library.

- **Save Selection as Design Block** stores the selected symbols and connections in the chosen library. Include interface labels so the saved boundary remains clear.

- **Save Current Sheet as Design Block** captures the sheet. Nested sheets are unsupported in 9.0 design blocks.

![Selection · Block library · As sheet](./assets/controls.svg)

- **Shift+B** places the selected block. With **Place as sheet** off, the copied items land on the current sheet and local labels share its scope.

- **Place as sheet** adds a child sheet instead. Inserted copies are independent of later library edits. In **8.0**, reuse a child schematic file directly.
