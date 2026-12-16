---
name: obsidian-markdown-tables
title: "Visual table editing and Markdown alignment"
description: "Move rows, sort by column and preserve pipes inside links and image sizes."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Insert table", "Row", "Column", "Align center"]
sources:
  - title: "Obsidian Help · Advanced formatting syntax"
    url: "https://help.obsidian.md/advanced-syntax"
  - title: "Obsidian Help · Views and editing mode"
    url: "https://help.obsidian.md/edit-and-read"
---

# Visual table editing and Markdown alignment

Live Preview exposes row and column controls while the note stores a Markdown table.

1. Run **Insert table** with `⌘P` (`Ctrl+P`). Use `Tab` and `Shift+Tab` between cells. Tab from the last cell adds a row.

2. Hover at the left or top edge and drag the row or column handle. Right-click a cell for **Add row below**, **Add column to the right** or **Sort by column (A to Z)** to reorder body rows by that column.

![Alignment markers in the separator row](./assets/markdown-tables.svg)

3. Choose **Align left**, **Align center** or **Align right** in the context menu. In Source mode place colons on the corresponding ends of the separator beneath the header.

4. Escape a literal pipe inside a cell as `\|`. Use `[[Note\|Label]]` or `![[image.png\|240]]` to keep the link or embed in one column.
