---
name: obsidian-multiple-cursors
title: "Multiple cursors, rectangular selections and line swaps"
description: "Edit disjoint positions or a vertical strip and assign shortcuts for moving whole lines."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Add cursor above", "Add cursor below", "Move line up"]
sources:
  - title: "Obsidian Help · Multiple cursors"
    url: "https://help.obsidian.md/multiple-cursors"
  - title: "Obsidian Help · Editing shortcuts"
    url: "https://help.obsidian.md/editing-shortcuts"
  - title: "Obsidian Help · Hotkeys"
    url: "https://help.obsidian.md/hotkeys"
---

# Multiple cursors, rectangular selections and line swaps

Each caret receives the same text. A selection at a caret is replaced when you type.

1. Hold `⌥` (`Alt`) and click additional positions in Editing view. For aligned carets, run **Add cursor above** or **Add cursor below** from `⌘P` (`Ctrl+P`).

2. Drag with `⇧⌥` (`Shift+Alt`) to select a rectangle across consecutive lines. Dragging with the middle mouse button works too.

![Caret placement and line movement](./assets/multiple-cursors.svg)

3. Press `Esc` or click without modifiers to return to a single caret. Select consecutive lines before moving them as a unit.

4. Under `Settings > Hotkeys` assign **Move line up** and **Move line down**, for example to `⌥↑/↓` (`Alt+↑/↓`) if free. Each invocation moves the range one row.
