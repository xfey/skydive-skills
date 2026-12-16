---
name: obsidian-embedded-query
title: "Embedded query blocks and reusable search results"
description: "Render a live search in a note, bookmark the same expression or copy a fixed list of results."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Search", "query", "Copy search results", "Bookmark current search..."]
sources:
  - title: "Obsidian Help · Search"
    url: "https://help.obsidian.md/plugins/search"
  - title: "Obsidian Help · Bookmarks"
    url: "https://help.obsidian.md/plugins/bookmarks"
---

# Embedded query blocks and reusable search results

The same vault query can live inside Markdown, in the sidebar or on the clipboard. Only copied results stay fixed.

1. Enable `Settings > Core plugins > Search`. Test the expression with `⇧⌘F` (`Ctrl+Shift+F`). Use **Show more context** to expand surrounding text and **Collapse results** for file names.

2. In a note type three backticks followed by `query`, put the search on its own line, then close with three backticks.

```query
tag:#parent -path:"archive/"
```

![Three destinations for one search expression](./assets/embedded-query.svg)

3. Switch to Reading view with `⌘E` (`Ctrl+E`) to see matching notes. Change the expression in Editing view. Use `query` for search syntax and `base` for a Bases definition.

4. For a sidebar shortcut enable **Bookmarks** under **Core plugins** and choose **Bookmark current search...**. For a snapshot open the menu beside the result count and choose **Copy search results**.
