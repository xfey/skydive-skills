---
name: obsidian-bases-formulas
title: "Bases formulas and computed properties"
description: "Combine note values and file metadata, reference another formula and guard division by zero."
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", "Add formula", "Computed properties"]
sources:
  - title: "Obsidian Help · Formulas"
    url: "https://help.obsidian.md/formulas"
  - title: "Obsidian Help · Functions"
    url: "https://help.obsidian.md/bases/functions"
  - title: "Obsidian Help · Bases syntax"
    url: "https://help.obsidian.md/bases/syntax"
---

# Bases formulas and computed properties

Formulas compute a value for each file. Changing an input updates the result without adding a YAML key to the note.

1. Enable `Settings > Core plugins > Bases`. In the toolbar use `Properties > Add formula`. Name the result and enter an expression in **Formula** without a leading equals sign.

2. Use `note.count` for a note property, `note["field name"]` for spaces and `file.size` for bytes. Name a formula `kib` and enter `file.size / 1024`.

![From file metadata to a rounded value](./assets/bases-formulas.svg)

3. Close the dialog and show the field in **Properties**. Reference it as `formula.kib` in a second expression. Avoid chains that refer back to themselves.

4. For numeric fields use `if(total > 0, count / total, 0)`. Keep the result numeric for sorting. Edit the original fields to change a computed value.
