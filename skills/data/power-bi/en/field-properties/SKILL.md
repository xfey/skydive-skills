---
name: power-bi-field-properties
title: "Display folders, summarization and data categories"
description: "Organize model fields and define their default aggregation, format and rendering."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Display folder", "Summarization", "Data category", "Image URL"]
sources:
  - title: "Create measures for data analysis in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-measures"
  - title: "Specify data categories in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-data-categorization"
  - title: "Display images in a table, matrix, or slicer in a report | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-images-tables"
  - title: "Work with aggregates (sum, average, and so on) in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/service-aggregates"
  - title: "Add hyperlinks (URLs) to a table or matrix | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-hyperlinks-in-tables"
---

# Display folders, summarization and data categories

Field properties affect how authors find and use values. A format string preserves the underlying number.

1. In **Model view**, select fields → **Properties → Display folder**. Enter `Metrics\Ratios` for nesting or `Metrics;Review` for two placements of the same object.

2. Select a numeric column → **Column tools → Summarization**. Use **Don't summarize** for codes or **Sum** for additive quantities. A visual's field menu can override the default.

![How field properties affect display](./assets/controls.svg)

3. For a ratio measure choose percentage formatting and set decimal places. `0.125` displays as `12.5%` at one decimal.

4. Under **Column tools → Data category**, assign **Web URL** for links or **Image URL** for pictures. Use directly accessible image addresses.

5. For maps categorize city and country separately. Include the country with ambiguous city names, or supply latitude and longitude without summing them.
