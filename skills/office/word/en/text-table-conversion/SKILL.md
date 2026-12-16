---
name: word-text-table-conversion
title: "Text-to-table separators and multi-key sorting"
description: "Convert delimited paragraphs into columns, sort intact rows by data type and recover delimited text."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Convert Text to Table", "Sort", "Header row", "Convert to Text"]
sources:
  - title: "Convert text to a table or a table to text | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/convert-text-to-a-table-or-a-table-to-text"
  - title: "Sort the contents of a table | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/sort-the-contents-of-a-table"
---

# Text-to-table separators and multi-key sorting

Conversion uses paragraph marks for rows and a chosen delimiter for columns. **Sort** uses the values in selected columns as keys.

1. Show ¶ with `⌘8` (`Ctrl+Shift+8`). For three columns, use two tabs per row. Use consecutive tabs to preserve an empty middle cell and keep commas within text intact.

2. Select the lines and choose `Insert > Table > Convert Text to Table`. Set **Separate text at > Tabs**, confirm the inferred column count and choose an AutoFit policy.

![Tabs divide cells and paragraphs divide rows](./assets/text-table-conversion.svg)

3. Select the table and choose `Table Layout > Sort`. Specify **Header row** to exclude labels. Set **Sort by**, choose **Number**, **Date** or **Text**, then add up to two **Then by** keys for ties.

4. Keep whole rows selected so neighboring cells follow each key. To reverse the structure, select `Table Layout > Convert to Text` and choose the output separator.
