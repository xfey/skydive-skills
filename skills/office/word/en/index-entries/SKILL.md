---
name: word-index-entries
title: "Mark Entry, XE fields and alphabetical indexes"
description: "Mark terms, subentries and ranges, then build a sorted index with consolidated page references."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Mark Entry", "XE", "INDEX", "Subentry"]
sources:
  - title: "Create and update an index in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/create-and-update-an-index"
  - title: "List of field codes in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/list-of-field-codes-in-word"
---

# Mark Entry, XE fields and alphabetical indexes

An **index** collects hidden XE fields. Multiple identical marks on the same page produce one page reference.

1. Select a term and use `References > Mark Entry` (Windows `Alt+Shift+X`). Edit **Main entry** to normalize wording, then fill **Subentry** to nest a term.

2. Choose **Mark** for one occurrence or **Mark All** for matching text throughout the document. To index a span, bookmark it with `Insert > Bookmark` and select **Page range** in the marking dialog.

![Marks collected by the INDEX field](./assets/index-entries.svg)

3. Toggle ¶ with `⌘8` (`Ctrl+Shift+8`) to inspect or delete a whole XE field. Hide the codes before calculating page numbers so their displayed width does not affect layout.

4. Choose `References > Insert Index` (Mac also `Insert > Index and Tables > Index`). Set columns, indentation and leader. After editing marks click the index and press `F9`.
