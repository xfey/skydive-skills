---
name: obsidian-search-scope
title: "Vault search operators and text scope"
description: "Restrict paths, names and tags, then require terms on one line, in one block or within one section."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Search", "path:", "section:", "block:", "line:"]
sources:
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
  - title: "Obsidian Help · Tags"
    url: "https://help.obsidian.md/tags"
---

# Vault search operators and text scope

Terms separated by spaces may match anywhere in a note. Scope operators require them to occur together within a smaller unit.

1. Enable `Settings > Core plugins > Search` and press `⇧⌘F` (`Ctrl+Shift+F`). Selecting text first seeds the search field. Quote an exact phrase with `"a b"`.

2. `file:` matches a filename, `path:` includes folders, `content:` targets contents and `tag:#parent` matches indexed tags. Combine them as `path:"A/" file:.md -tag:#skip`.

![After filename filtering, narrow the text match](./assets/search-scope.svg)

3. Group both words inside the operator. `line:(a b)` requires one common line. `line:a line:b` permits separate lines. `block:` parses Markdown and can be slower.

4. Use uppercase `OR` for alternatives and `-` for exclusion, as in `(tag:#a OR tag:#b) -path:"old/"`. In **Search settings**, enable **Explain search terms** to inspect grouping.
