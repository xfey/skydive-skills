---
name: power-bi-numeric-range
title: "Numeric range parameters and what-if measures"
description: "Generate selectable values and feed the current choice into a measure."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["What-if", "Numeric range", "SELECTEDVALUE"]
sources:
  - title: "Create and use parameters to visualize variables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-what-if"
---

# Numeric range parameters and what-if measures

A disconnected parameter table changes a calculation through DAX without filtering fact rows by a relationship.

1. Open **Modeling → New parameter → Numeric range**. For `Rate` choose **Decimal number**, minimum `0`, maximum `0.50` and increment `0.05`.

2. Select **Add slicer to this page**. Creating the parameter adds a table of 11 possible values and a measure for the current selection.

![Rate and resulting multiplier](./assets/controls.svg)

3. Use the generated measure or define `Chosen = SELECTEDVALUE(Rate[Rate], 0)`. Zero is the fallback when there is no single value.

4. With an existing `[Base]` measure, create `Adjusted = [Base] * (1 + [Chosen])`. Format the selector as a percentage without multiplying by 100.

5. Above 1,000 distinct values Power BI samples the series. Increase the increment to keep every required stop available.
