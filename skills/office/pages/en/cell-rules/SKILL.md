---
name: pages-cell-rules
title: "Custom cell formats and conditional highlighting"
description: "Separate numeric display tokens from ordered rules that change a cell’s appearance."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Data Format", "Custom Format", "Conditional Highlighting", "Combine Rules"]
sources:
  - title: "Highlight cells conditionally in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/highlight-cells-conditionally-tan1c959548d/15.4/mac/1.0"
  - title: "Create a custom table cell format in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/create-a-custom-table-cell-format-tan090042718/16.0/mac/1.0"
  - title: "Format dates, currency, and more in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/format-dates-currency-and-more-tan0e0aa7b51/14.4/mac/1.0"
---

# Custom cell formats and conditional highlighting

Separate numeric display tokens from ordered rules that change a cell’s appearance.

1. Select cells and choose `Format > Cell > Data Format > Create Custom Format`. Name the format and choose a number, date and time, or text type.

2. Drag tokens into the format field. Use their arrows for digits and separators. Type literal units beside a number token to show a suffix while retaining a numeric input.

3. Use `Cell > Conditional Highlighting > Add a Rule` for value-dependent color. Match the rule type to the data, then enter a threshold or use the cell reference button to compare cells.

![Stored value — Numeric · Custom format — Literal suffix · Rule — First match wins](./assets/diagram.svg)

4. Pick **Custom Style** for fill, font color or weight. The first matching rule determines the result. Drag a more specific rule above a broader one when both would match.

5. To reuse a rule, select the source and destination cells together and choose `Show Highlighting Rules > Combine Rules`. To change the underlying display pattern use **Edit Custom Format** instead.
