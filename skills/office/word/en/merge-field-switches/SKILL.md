---
name: word-merge-field-switches
title: "MERGEFIELD number and date format switches"
description: "Apply Word field switches to numeric and date values read from Excel and diagnose misplaced formatting."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["MERGEFIELD", "Numeric picture", "Date switch", "Mail Merge"]
sources:
  - title: "Format field results | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/format-field-results"
  - title: "Field codes: MergeField field | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/field-codes-mergefield-field"
  - title: "Mail merge using an Excel spreadsheet in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/mail-merge-using-an-excel-spreadsheet"
---

# MERGEFIELD number and date format switches

Excel display formats may disappear during mail merge. A **MERGEFIELD** picture switch formats the value Word actually receives.

1. Add a field with `Mailings > Insert Merge Field`. Select it and press `Shift+F9`, or toggle all codes with `⌥F9` (`Alt+F9`). On Mac add Fn if needed. Edit inside the existing braces.

2. For a numeric Amount use `{ MERGEFIELD Amount \# "#,##0.00" }`. A zero requires a digit, a hash shows an optional digit. Match decimal and grouping separators to regional settings.

![Incoming value, field switch and displayed result](./assets/merge-field-switches.svg)

3. For a true date use `{ MERGEFIELD Date \@ "yyyy-MM-dd" }`. Uppercase M means month, lowercase m means minute. Both platforms use the same switch names, including the backslash.

4. Toggle back, press `F9` and use **Preview Results**. `\* MERGEFORMAT` preserves the previous result’s text formatting. It cannot restore an Excel number mask. If Word receives mixed text and numbers, normalize the source column or merge a text helper column.
