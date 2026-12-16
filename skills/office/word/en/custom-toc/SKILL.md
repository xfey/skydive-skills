---
name: word-custom-toc
title: "Custom table of contents and style-level mapping"
description: "Map source styles to TOC levels, format generated entries and choose the appropriate update scope."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Custom Table of Contents", "TOC", "Show levels", "Tab leader"]
sources:
  - title: "Insert a table of contents | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/insert-a-table-of-contents"
  - title: "Format or customize a table of contents in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/format-or-customize-a-table-of-contents-in-word"
  - title: "Complex Documents - Microsoft Word Intermediate User's Guide - Table of Contents - Table of Authorities - Cross-References"
    url: "https://www.addbalance.com/usersguide/complex_documents.htm"
---

# Custom table of contents and style-level mapping

An automatic **table of contents** reads headings or explicitly mapped styles. The **TOC 1**, **TOC 2** styles format its output.

1. Apply Heading 1–3 in the body with `⌘⌥1/2/3` (`Ctrl+Alt+1/2/3`). Choose `References > Table of Contents > Custom Table of Contents` (Mac also `Insert > Index and Tables`).

2. Set **Show levels** for heading depth. In **Options**, enter a TOC level beside each additional source style. Clear unwanted assignments and disable **Outline levels** if only mapped styles should contribute.

![Source style, TOC level and generated style](./assets/custom-toc.svg)

3. Enable **Right align page numbers** and choose **Tab leader**. Set **Formats** to **From template** to enable **Modify**, then edit each TOC style’s indent, font and spacing.

4. Click inside the table and press `F9`. Update page numbers only after pure reflow. Use **Update entire table** for renamed, added or removed headings. Direct edits to generated text disappear on rebuild.
