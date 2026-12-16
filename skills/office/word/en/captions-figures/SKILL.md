---
name: word-captions-figures
title: "Caption sequences and tables of figures"
description: "Build separate figure and table sequences, include heading numbers and regenerate caption lists by label."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Caption", "SEQ", "Table of Figures", "Chapter number"]
sources:
  - title: "Add, format, or delete captions in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/add-format-or-delete-captions-in-word"
  - title: "Insert a table of figures | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-a-table-of-figures"
---

# Caption sequences and tables of figures

**Insert Caption** creates a SEQ field for the chosen label. The **Caption** paragraph style controls its appearance independently of the counter.

1. Select the object and choose `References > Insert Caption` (Mac also `Insert > Caption`). Choose **Label** or **New Label**, set **Position** above or below, then append the description after the number.

2. For `2-1` numbering, use a multilevel list linked to Heading 1 for chapters. In **Numbering** enable **Include chapter number**, select the chapter style and choose a separator.

![Each label advances its own sequence](./assets/captions-figures.svg)

3. Keep captions in the main text for predictable sequence order. For an inline picture with a caption below, set **Keep with next** on the picture paragraph.

4. After moving objects press `⌘A` (`Ctrl+A`), then `F9`. Choose `References > Insert Table of Figures` for one **Caption label** at a time. Use **Update entire table** when captions change.
