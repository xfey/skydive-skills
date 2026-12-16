---
name: obsidian-outline-folding
title: "Heading folds, list depth and Outline moves"
description: "Collapse nested content at the caret or across a note and move entire sections from Outline."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Fold heading", "Fold indent", "Outline"]
sources:
  - title: "Obsidian Help · Folding"
    url: "https://help.obsidian.md/folding"
  - title: "Obsidian Help · Outline"
    url: "https://help.obsidian.md/plugins/outline"
---

# Heading folds, list depth and Outline moves

A heading owns text up to the next heading of equal or higher rank. Indented items follow their parent line.

1. In `Settings > Editor` enable **Fold heading** and **Fold indent**. Hover beside a heading or list parent and click its disclosure arrow.

2. Under `Settings > Hotkeys` bind **Toggle fold on the current line** to a free combination such as `⇧⌘J` (`Ctrl+Shift+J`) if available. Assign **Fold more** and **Fold less** separately for incremental depth changes.

![Scope of a heading fold](./assets/outline-folding.svg)

3. Use `⌘P` (`Ctrl+P`) for **Fold all headings and lists** or **Unfold all headings and lists**. Folding leaves the text in place.

4. Enable `Settings > Core plugins > Outline` and run **Show outline**. Click an entry to jump, or drag it to move the heading and its section in the note.
