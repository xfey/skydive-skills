---
name: power-bi-time-intelligence
title: "Year-to-date, prior periods and rolling windows"
description: "Build classic date-column measures with cumulative, shifted and trailing periods."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Time intelligence", "TOTALYTD", "SAMEPERIODLASTYEAR", "DATEADD", "DATESINPERIOD"]
sources:
  - title: "Set and use date tables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables"
  - title: "Time intelligence functions | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/time-intelligence-functions-dax"
  - title: "DATESINPERIOD | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/datesinperiod-function-dax"
  - title: "Create and use parameters to visualize variables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-what-if"
---

# Year-to-date, prior periods and rolling windows

Use a marked date table related to the fact date. Put its dates on the axis and start with a base measure `[Total]`.

1. In **Modeling → New measure**, `YTD = TOTALYTD([Total], 'Date'[Date])` accumulates from January 1 through the last visible date by default.

2. `PY = CALCULATE([Total], SAMEPERIODLASTYEAR('Date'[Date]))` shifts the current period back a year. Compare like periods using `DIVIDE([Total]-[PY], [PY])`.

![June context · calendar year](./assets/controls.svg)

3. For the preceding month use `CALCULATE([Total], DATEADD('Date'[Date], -1, MONTH))`. Date-column syntax expects a contiguous current interval.

4. `Rolling = CALCULATE([Total], DATESINPERIOD('Date'[Date], MAX('Date'[Date]), -3, MONTH))` anchors the window at the current endpoint.

5. For three completed months before the current month, replace the anchor with `EOMONTH(MAX('Date'[Date]), -1)`. Dates outside the calendar cannot contribute.
