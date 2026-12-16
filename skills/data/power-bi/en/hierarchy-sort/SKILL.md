---
name: power-bi-hierarchy-sort
title: "Hierarchy levels and Sort by column"
description: "Order month labels by number and control whether a drill retains parent groups."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Hierarchy", "Sort by column", "Drill down", "Month order"]
sources:
  - title: "Sort one column by another column in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-sort-by-column"
  - title: "Line charts in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-line-chart"
  - title: "Use drill mode to explore visuals in the Power BI service | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/consumer/end-user-drill"
  - title: "Understand star schema and the importance for Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
  - title: "Configure hierarchies | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/training/modules/configure-semantic-model-power-bi/5-hierarchies"
---

# Hierarchy levels and Sort by column

Sort metadata maps each displayed label to one sort value at the same grain.

1. Create `MonthNo = MONTH('Date'[Date])` and `MonthName = FORMAT('Date'[Date], "MMM")` in the same date table.

2. In **Report view** select `MonthName` in **Data** → **Column tools → Sort by column** and choose `MonthNo`. Set the chart to ascending label order.

![Label order versus calendar order](./assets/controls.svg)

3. For a year-month label sort by `YEAR('Date'[Date])*100 + MONTH('Date'[Date])` in a separate column. Month names alone repeat across years.

4. For a reusable hierarchy, right-click the year column in **Data** to create a hierarchy. Add quarter and month from the same table in that order. Alternatively, stack the three fields on a single chart’s X-axis.

5. Drill on one point to see only its children. Moving to the next level groups all parents together. Expanding one level keeps parent labels, separating identical months across years.
