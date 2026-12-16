---
name: word-table-pagination
title: "Repeating table headers and row breaks"
description: "Repeat leading rows across automatic page breaks and control whether a single row or a group can split."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Repeat Header Rows", "Table Properties", "Allow row to break across pages", "Keep with next"]
sources:
  - title: "Repeat table header on subsequent pages in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/repeat-table-header-on-subsequent-pages"
  - title: "Set or change table properties | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/security-privacy/set-or-change-table-properties"
---

# Repeating table headers and row breaks

**Repeat Header Rows** reuses the first rows of one continuous table. **Allow row to break across pages** governs the contents of each row.

1. Select the first row or a contiguous block starting with it. Choose `Table Layout > Repeat Header Rows` or `Table Properties > Row > Repeat as header row at the top of each page`.

2. Look in **Print Layout** or print preview. Edit the original header to change all copies. A manual page break inside the table prevents automatic repetition at that boundary.

![Automatic page breaks and repeating headers](./assets/table-pagination.svg)

3. Select body rows and open `Table Properties > Row`. Clear **Allow row to break across pages** to push a short row intact to the next page. Leave it enabled for rows longer than a page.

4. To keep a short group together apply **Paragraph > Line and Page Breaks > Keep with next** to all but its last row. A row setting alone cannot bind adjacent rows.
