---
name: obsidian-find-replace
title: "Find, select all matches and replace in one note"
description: "Step through occurrences, select every match or replace current-file text in one operation."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Find and replace", "Find all", "Replace all"]
sources:
  - title: "Obsidian Help · Find and replace"
    url: "https://help.obsidian.md/find-and-replace"
  - title: "Obsidian Help · Multiple cursors"
    url: "https://help.obsidian.md/multiple-cursors"
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
---

# Find, select all matches and replace in one note

The editor’s find bar acts on the active note. Vault search opens separately with `⇧⌘F` (`Ctrl+Shift+F`).

1. Press `⌘F` (`Ctrl+F`) or choose `More options > Find...`. Enter the text, then use **Previous** and **Next** to step between occurrences.

2. In Editing view use **Find all** to select all occurrences. Typing replaces the active selections. `Esc` returns to a single caret after leaving the bar.

![Selection and replacement scope](./assets/find-replace.svg)

3. Press `⌥⌘F` (`Ctrl+H`) or run **Find and replace in note** from the command palette. Fill in **Find...** and **Replace...**.

4. Choose **Replace** to change only the current occurrence. **Replace all** applies the replacement throughout this file. Leave the replacement empty to delete matched text.
