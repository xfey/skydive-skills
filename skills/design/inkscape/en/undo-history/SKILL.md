---
name: inkscape-undo-history
title: "Undo history and grouped edits"
description: "Navigate a document’s edit sequence and inspect repeated operations."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Undo History", "Undo", "Redo", "Grouped actions"]
sources:
  - title: "Inkscape · Guide · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 source · undo-history.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/undo-history.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Undo history and grouped edits

Navigate a document’s edit sequence and inspect repeated operations.

1. Open **Edit → Undo History** with **⇧⌘H** (**Ctrl+Shift+H**). The highlighted row marks the current document state.

2. Select an earlier row to undo later actions in sequence. Expand a grouped row to inspect the individual changes stored inside it.

![Undo history and grouped edits · Grouped actions · Undo · Redo](./assets/controls.svg)

3. Click a later row to redo through that point. For single steps use **⌘Z** (**Ctrl+Z**) and **⇧⌘Z** (**Ctrl+Shift+Z**).

4. Making a new edit from an earlier state discards the pending redo sequence. Save a separate copy if both results are needed after closing the document.
