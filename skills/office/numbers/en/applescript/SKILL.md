---
name: numbers-applescript
title: "Inspect Numbers objects in Script Editor"
description: "Use the scripting dictionary to target the correct document, sheet, table and cell."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["AppleScript", "Script Editor", "Dictionary", "Cell"]
sources:
  - title: "View an app’s scripting dictionary in Script Editor on Mac · Apple Support"
    url: "https://support.apple.com/guide/script-editor/view-an-apps-scripting-dictionary-scpedt1126/mac"
  - title: "Use sheets in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/use-sheets-tan51dd0e058/15.4/mac/1.0"
  - title: "Add or delete a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-or-delete-a-table-tandfc7ebc28/16.0/mac/1.0"
---

# Inspect Numbers objects in Script Editor

Use the scripting dictionary to target the correct document, sheet, table and cell.

1. In **Script Editor** choose `Window > Library`, double-click Numbers and choose **AppleScript** from the Language menu. Alternatively use `File > Open Dictionary` and select Numbers.

2. Select a suite to inspect its classes and properties. Follow the containment order `document → sheet → table → cell`. Each table on a sheet can have a B2.

3. In a new script enter `tell application "Numbers" to get name of every sheet of front document`. Press ⌘R with a spreadsheet open to list sheet names in the result pane.

![Document → Front document → Sheet 1 · Table → Table 1 → Cell B2 · Property → value → Result](./assets/diagram.svg)

4. Read a cell with `tell application "Numbers" to get value of cell "B2" of table 1 of sheet 1 of front document`. Numeric indexes start at 1.

5. Replace `table 1` and `sheet 1` with quoted names such as `table "Data" of sheet "Input"` to follow named objects after reordering. Keep scripting terms in English regardless of interface language.
