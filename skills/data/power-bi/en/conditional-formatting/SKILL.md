---
name: power-bi-conditional-formatting
title: "Conditional colors, data bars, icons and links"
description: "Drive a table or matrix cell's appearance from an aggregated value or DAX expression."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Conditional formatting", "Data bars", "Icons", "Field value", "Web URL"]
sources:
  - title: "Apply conditional formatting in tables and matrices | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-conditional-table-formatting"
  - title: "Add hyperlinks (URLs) to a table or matrix | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-hyperlinks-in-tables"
---

# Conditional colors, data bars, icons and links

The formatted column and the field driving its format can differ. Both evaluate at the cell's grain.

1. Select a table or matrix. Open a value field's menu → **Conditional formatting → Background color** or **Font color**.

2. Choose **Gradient** for a continuous color scale. Set minimum, maximum and an optional midpoint such as zero for signed values.

![Three encodings of a signed value](./assets/controls.svg)

3. Use **Rules** for discrete bands. For a ratio of 80% set a **Number** threshold of `0.8`. **Percent** refers to the span of the data range.

4. For **Field value**, base the color on a text measure such as `Tint = IF([Delta] < 0, "#FF907D", "#59D6B2")`.

5. **Data bars** encode magnitude and **Icons** mark bands. Choose **Web URL** with a URL field to make the displayed text clickable.
