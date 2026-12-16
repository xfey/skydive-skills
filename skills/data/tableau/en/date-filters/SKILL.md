---
name: tableau-date-filters
title: "Relative date windows and latest-date presets"
description: "Distinguish a rolling calendar period from a fixed interval and a workbook’s latest available date."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Relative Date", "Range of Dates", "Latest date"]
sources:
  - title: "Tableau · Filter Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering.htm"
  - title: "Tableau · Create Relative Date Filters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/qs_relative_dates.htm"
  - title: "Tableau · Tableau's Order of Operations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/order_of_operations.htm"
---

# Relative date windows and latest-date presets

Calendar time and the most recent record can differ when a source refresh lags.

1. Drag the date to **Filters**. Choose **Relative Date**, a unit and a count. The last three months include the entire current calendar month, even future days.

2. Choose **Range of Dates** for fixed bounds. With a discrete date part, selecting one month number can include that month across several years.

![Relative Date · Fixed range · Latest date](./assets/controls.svg)

3. For a discrete date filter choose **General → Filter to latest date value when workbook is opened**. This initializes the selection from the data.

4. The latest-date preset is determined after data source filters and before context, then applied as a dimension filter. A narrower worksheet context may exclude that date entirely.
