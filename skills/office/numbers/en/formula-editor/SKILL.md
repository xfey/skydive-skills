---
name: numbers-formula-editor
title: "Formula Editor and argument tokens"
description: "Insert functions, replace references and trace a syntax error to its source cell."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Formula Editor", "Functions Browser", "Arguments", "Syntax Error"]
sources:
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Use the Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/numbers/use-the-formulas-and-functions-help-tana56212d7c/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# Formula Editor and argument tokens

Insert functions, replace references and trace a syntax error to its source cell.

1. Select a result cell and type `=` to open an empty **Formula Editor**. Double-click a formula cell or press ⌥Return to edit its existing expression.

2. Search the **Functions Browser** on the right, then double-click a function. Its required and optional arguments appear as tokens. Use `Help > Formulas and Functions Help` for definitions.

3. Select a token and drag across cells, type a constant or use the argument arrow to choose a mode. Select an existing reference before clicking its replacement.

![Open → = → Functions · Arguments → SUM → A2:A9 · Finish → Return · Esc → Save · discard](./assets/diagram.svg)

4. Use ⌥ plus an arrow to select a cell and ⌥⇧ plus an arrow to resize a reference. Press Return or Tab to commit, Esc to discard. In the open editor, ⌃= converts the formula to text.

5. Click the error icon in the result cell for the message. If it names a linked cell, click that reference to jump directly to the offending input.
