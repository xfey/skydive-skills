---
name: word-line-numbering
title: "Line number intervals, restarts and paragraph exclusions"
description: "Set a line-count interval, restart per page or section and exclude selected paragraphs from numbering."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Line Numbers", "Count by", "Restart Each Section", "Suppress line numbers"]
sources:
  - title: "Add or remove line numbers | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/add-or-remove-line-numbers"
  - title: "Insert a section break | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-a-section-break"
---

# Line number intervals, restarts and paragraph exclusions

**Line Numbers** count physical text lines. Changing margins, font size or column width can renumber later lines without changing the paragraph count.

1. Switch to `View > Print Layout` and open `Layout > Line Numbers`. For detailed settings use `Format > Document > Layout > Line Numbers` on Mac or **Line Numbering Options** on Windows.

2. Choose **Continuous**, **Restart Each Page** or **Restart Each Section**. Use section breaks around a limited range and set **Apply to** to this section.

![A second page begins in the same section](./assets/line-numbering.svg)

3. Enable **Add line numbering**. Set **Start at** to 1 and **Count by** to 5 for markers at 5, 10 and 15. **From text** changes the gap between number and body.

4. Use `Paragraph > Line and Page Breaks > Suppress line numbers` on a heading style to exclude those paragraphs. Table cell lines, headers and note text do not receive individual body line numbers.
