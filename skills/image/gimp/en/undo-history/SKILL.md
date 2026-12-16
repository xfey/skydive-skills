---
name: gimp-undo-history
title: "Undo history and alternate versions"
description: "Return to an intermediate state without discarding a later variation."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Undo History", "Redo", "Duplicate", "XCF", "Workspace"]
sources:
  - title: "GIMP 3.0 — Undo History Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-undo-dialog.html"
  - title: "GIMP 3.0 — Undoing"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-undo.html"
---

# Undo history and alternate versions

Each image has a linear history. A fresh edit after undo removes the redo branch.

`Windows > Dockable Dialogs > Undo History` · **Cmd+Z** (Windows/Linux **Ctrl+Z**)

1. The shortcut steps back once. In the dialog click a thumbnail to jump across several operations.
2. Click a later row to redo through that operation. Moving between rows alone keeps both directions available.
3. At the state worth preserving, use `Image > Duplicate`. The copy starts its own history with the current layer stack.

![History · Step back · Duplicate](./assets/diagram.svg)

4. Return to the original and select a later state before continuing. Clearing history frees memory and removes all these return points.
5. Save separate XCF versions for durable milestones. Closing the image discards its undo history even after saving.
