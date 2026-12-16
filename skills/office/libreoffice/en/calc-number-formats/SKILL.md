---
name: libreoffice-calc-number-formats
title: "Custom number formats and elapsed time"
description: "Display padding, signs and durations without changing stored values."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Number Formats", "Format Code", "Elapsed Time"]
sources:
  - title: "User-defined Number Formats"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/format_value_userdef.html"
  - title: "Number Format Codes"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05020301.html"
  - title: "Calculating Time Differences"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/calc_timevalues.html"
---

# Custom number formats and elapsed time

Press `⌘1` (`Ctrl+1`) to open **Format Cells**, then choose a user-defined format on **Numbers**. Locale determines decimal and grouping symbols.

1. In **Format Code**, `0` requires a digit and `#` is optional. `0000` displays 7 as 0007 while preserving its numeric value.

2. Separate positive, negative, zero and text sections with semicolons. For example `0.00;(0.00);"-";@` uses parentheses for negatives.

![Padding · Negative · Duration](./assets/calc-number-formats.svg)

3. Use `[HH]:MM` to show elapsed hours beyond 24. `HH:MM` wraps to a clock time at midnight.

4. Add the code and apply it. Display rounding leaves the calculation value intact under the default calculation settings.
