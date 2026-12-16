---
name: word-section-breaks
title: "Section breaks, page parity and section formatting"
description: "Select a section start by page position and preserve the intended layout when merging sections."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Section Break", "Continuous", "Odd Page", "Even Page"]
sources:
  - title: "Insert a section break | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-a-section-break"
  - title: "Use section breaks to change the layout or formatting in one section of your Word document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/use-section-breaks-to-change-the-layout-or-formatting-in-one-section-of-your-word-document"
---

# Section breaks, page parity and section formatting

A **page break** pushes text forward. A **section break** also creates a boundary for margins, columns, numbering and other page settings.

1. Show ¶ with `⌘8` (`Ctrl+Shift+8`). Position the caret before the new section and open `Layout > Breaks > Section Breaks`.

2. **Next Page** starts on a fresh page. **Continuous** starts at the insertion point when page geometry permits, useful for a change of columns.

![Section 1 ends on page 3](./assets/section-breaks.svg)

3. **Odd Page** or **Even Page** advances to the next matching page. Word may insert a blank reverse side visible only in print preview or PDF.

4. To change a boundary choose **Section start** on the Layout tab of `Format > Document` (Windows **Page Setup**). Deleting a break merges both sections using the following section’s formatting.
