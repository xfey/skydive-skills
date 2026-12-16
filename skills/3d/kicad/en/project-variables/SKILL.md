---
name: kicad-project-variables
title: "Project text variables and field substitution"
description: "Reuse revision strings and live field values across schematic and board text."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Text Variables", "Field Substitution", "PROJECTNAME", "Schematic Setup"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Text variables"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#schematic-setup-text-variables"
  - title: "KiCad 9.0 · PCB Editor · Text variables"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-text-variables"
  - title: "KiCad 9.0 · Schematic Editor · Text variables"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#text-variables"
---

# Project text variables and field substitution

Open **File → Schematic Setup → Text Variables** or **File → Board Setup → Text Variables**. Both editors share the project’s variable definitions.

- **Add** a name such as `REVISION_ID` and a replacement string. Enter just the name in the definition, without delimiters.

- **T** in the Schematic Editor starts text. Type `${REVISION_ID}` to show the stored string. The same expression works in board text.

![Definition · Shared value · Two drawings](./assets/controls.svg)

- **Built-in variables** such as `${PROJECTNAME}` resolve from the current project. Use `${R1:VALUE}` in schematic text to reference a symbol field by designator.

- **Edit the definition** to update all dependent text. Library paths use the separate path configuration dialog. A text substitution cannot relocate a library.
