---
name: word-styleref-headers
title: "Running headers with the StyleRef field"
description: "Retrieve the first or last matching heading on a page and display its number separately from its text."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["StyleRef", "Running header", "Heading 1", "Field codes"]
sources:
  - title: "Field codes: StyleRef field | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/field-codes-styleref-field"
  - title: "Using Fields in Microsoft Word - a Tutorial in the Intermediate Users' Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/fields.htm"
---

# Running headers with the StyleRef field

**StyleRef** reads styled text from the body. One shared header can follow chapter changes without a section break at each heading.

1. Apply Heading 1 to each chapter with `⌘⌥1` (`Ctrl+Alt+1`). Double-click the header. Choose `Insert > Field` (Windows `Insert > Quick Parts > Field`) and select **StyleRef** under **Links and References**.

2. Choose the exact style name or insert `{ STYLEREF "Heading 1" }` using `⌘F9` (`Ctrl+F9`). The default search starts at the top of the printed page.

![A page with “2 Methods” above “3 Results”](./assets/styleref-headers.svg)

3. Add `\l` (lowercase L) to start at the bottom. With no match on the page, Word normally carries the previous heading forward, searching ahead if none precedes it.

4. For a numbered heading, insert a second field with `\n` to return the paragraph number. Use `Shift+F9` to edit one code and `F9` to refresh its result.
