---
name: obsidian-search-tasks-properties
title: "Task state, property queries and regular expressions"
description: "Search checkbox blocks and YAML values, distinguish absent and empty properties and apply regex patterns."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Search", "task-todo:", "task-done:", "regex", "YAML"]
sources:
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
  - title: "Obsidian Help · Basic formatting syntax"
    url: "https://help.obsidian.md/syntax"
---

# Task state, property queries and regular expressions

Task operators inspect Markdown checkboxes. Bracket expressions inspect properties at the file level.

1. Enable `Settings > Core plugins > Search`. Press `⇧⌘F` (`Ctrl+Shift+F`). Use `task:term` for either state, `task-todo:term` for unfinished items and `task-done:term` for completed ones.

2. Use `[key]` for presence, `-[key]` for absence and `[key:value]` to test a value. `[state:A OR B] task-todo:(a b)` combines file and task conditions.

![Property presence and empty values](./assets/search-tasks-properties.svg)

3. `[key:null]` requires a key with no value. An empty string `""` or list `[]` is a stored value and fails that test.

4. Wrap JavaScript regex in slashes. `file:/^\d{4}-\d{2}-\d{2}/` matches a date prefix. Use **Match case** for the query or `match-case:ABC` and `ignore-case:abc` per term.
