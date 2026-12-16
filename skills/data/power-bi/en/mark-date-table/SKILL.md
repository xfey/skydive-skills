---
name: power-bi-mark-date-table
title: "Mark as date table and Auto date/time"
description: "Set one calendar for classic time intelligence and replace hidden date hierarchies."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Mark as date table", "Auto date/time", "Time intelligence"]
sources:
  - title: "Set and use date tables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables"
  - title: "Apply auto date/time in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-auto-date-time"
  - title: "Design guidance for date tables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables"
  - title: "Dynamic M query parameters in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# Mark as date table and Auto date/time

A shared date dimension gives related fact tables the same year, period and day filters.

1. Use **Modeling → New table** with `CalendarDays = CALENDARAUTO()` for full calendar years, or set explicit bounds with `CALENDAR`.

2. Use a unique, contiguous, nonblank date column. Date/time values must share one time of day. Remove time components from the matching fact key.

![Date column validation](./assets/controls.svg)

3. Select the table → **Table tools → Mark as date table** and pick the date column. Calendar-based builds can place this under **Calendar options**.

4. Create the active `1:*` relationship to the fact date. Use the dimension's year and month columns in visuals, replacing fields from automatic hierarchies.

5. Under **File → Options and settings → Options → Current File → Data Load**, clear **Auto date/time**. This removes hidden date tables. The global setting affects new files.
