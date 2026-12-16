---
name: libreoffice-writer-table-flow
title: "Repeating table headers and row breaks"
description: "Control pagination at table, heading and row level."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Repeat Heading", "Row Break", "Text Flow"]
sources:
  - title: "Header Rows Repeat Across Pages"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/HeadingRowsRepeat.html"
  - title: "Row to Break Across Pages"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/RowSplit.html"
  - title: "Text Flow"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/05090300.html"
---

# Repeating table headers and row breaks

Click inside the table and open `Table > Properties > Text Flow` to set page and column behavior.

1. Allow the table to split across pages for long content. Keeping the entire table together can move it to the next page.

2. Enable **Repeat heading** and set how many initial rows make up the header. The copies follow edits to the original rows.

![First page · Break · Next page](./assets/writer-table-flow.svg)

3. `Table > Header Rows Repeat Across Pages` toggles repetition. Separate tables created by splitting have independent headers.

4. `Table > Row to Break Across Pages` lets a tall row continue below a break. Turn it off to keep a short row intact.
