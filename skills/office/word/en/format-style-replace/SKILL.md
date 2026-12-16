---
name: word-format-style-replace
title: "Format-only replacement and style migration"
description: "Replace a paragraph style without retyping text or apply character formatting only to wildcard matches."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Replace", "Format", "Style", "No Formatting"]
sources:
  - title: "Find and replace text in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/find-and-replace-text-in-word"
  - title: "Customize or create new styles in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/customize-or-create-new-styles"
---

# Format-only replacement and style migration

Each box in **Find and Replace** holds independent text and formatting criteria. A blank text box can still carry a style condition.

1. Open `Edit > Find > Advanced Find and Replace > Replace` and expand it (Windows `Ctrl+H > More`). Disable wildcards. Click each box in turn and use **No Formatting** to clear stored filters.

2. Leave **Find what** empty. Choose `Format > Style` and pick the source paragraph style. Click in the empty **Replace with** box and choose the destination style the same way.

![Format-only replacement with empty text boxes](./assets/format-style-replace.svg)

3. Read the format descriptions beneath both boxes. **Replace All** changes the style while retaining the words. Directly applied bold or color may remain.

4. For digit-only formatting clear both style conditions, enable **Use wildcards**, find `[0-9]@` and replace with `^&` plus `Format > Font > Bold`. Clear those conditions before another search.
