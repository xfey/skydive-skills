---
name: numbers-date-duration
title: "Date, time and duration arithmetic"
description: "Subtract timestamps across midnight and choose consistent units for elapsed time."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Date & Time", "Duration", "Custom Units"]
sources:
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# Date, time and duration arithmetic

Subtract timestamps across midnight and choose consistent units for elapsed time.

1. Choose `Format > Cell > Data Format > Date & Time` for timestamps. Use the **Date** and **Time** menus independently. **None** hides that component while retaining its value.

2. Insert the current date with ⌃⇧⌘D or time with ⌃⇧⌘T. Typing a time alone supplies today’s date. Include dates at both ends of an overnight interval so the second timestamp falls on the following day.

3. Use `=B2-A2` for elapsed time and choose **Duration** for the result. Adding that duration to A2 returns the end timestamp.

![Start → 03-04 → 23:30 · End → 03-05 → 01:00 · B2 − A2 → 1 h 30 m → 90 min](./assets/diagram.svg)

4. Under **Automatic Units**, adjust **Style** to show or hide unit labels. Under **Custom Units**, click the ends of the selector to set the largest and smallest visible units.

5. Units span weeks to milliseconds. Choose minutes alone to display 1 h 30 m as 90 min. Finer stored units still participate in arithmetic.
