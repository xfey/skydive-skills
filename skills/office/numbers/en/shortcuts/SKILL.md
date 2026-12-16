---
name: numbers-shortcuts
title: "Numbers actions in macOS Shortcuts"
description: "Choose a target table, pass ordered values to a new row and route an exported file."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Shortcuts", "Add Row", "Export", "Save File"]
sources:
  - title: "What’s new in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/whats-new-tan700f60676/mac"
  - title: "Create a custom shortcut on Mac · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/create-a-custom-shortcut-apd84c576f8c/mac"
  - title: "Export to other file formats in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/export-to-excel-or-another-file-format-tan3b922d4ad/15.4/mac/1.0"
---

# Numbers actions in macOS Shortcuts

Choose a target table, pass ordered values to a new row and route an exported file.

1. In **Shortcuts** on Mac click **+**. Search the action list for **Numbers**, then double-click an action or drag it into the editor. Available actions depend on the installed Numbers version.

2. Choose a create or open action to work with a spreadsheet. In an action for adding a row, set the spreadsheet, sheet and table separately. A sheet can contain several independent tables.

3. Supply a **List** of values in destination column order. Pass the list variable to the row action, then choose the insertion end offered by the action. A single joined string is one value.

![Input → List → A · B · C · Numbers → Sheet → Table → + Row · Output → Export → Save File](./assets/diagram.svg)

4. For file conversion in Numbers 14.4 or later, add the Numbers export action, specify the spreadsheet and output format, then pass the resulting file to **Save File**.

5. Click the run button in the shortcut editor. Each execution of the row action adds another record. For a read-only conversion, use just the file input, export and save actions.
