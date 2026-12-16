---
name: tableau-dynamic-parameters
title: "Parameter domains and dynamic opening values"
description: "Configure a typed scalar, a refreshed list or range and a view-independent opening default."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Create Parameter", "Current value", "Dynamic parameter"]
sources:
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
  - title: "Tableau · Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod.htm"
  - title: "Tableau · Example – Swap Measures Using Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_swap.htm"
---

# Parameter domains and dynamic opening values

A parameter holds one workbook-wide value. Its control changes a view only where a calculation, filter or reference uses it.

1. From the **Data** pane menu choose **Create Parameter**. Set the data type and **Current value**. Under **Allowable values**, **All** accepts any valid input and **List** limits choices.

2. For a numeric or date **Range**, set bounds and step size. Use **Show Parameter** to expose a slider, entry field or list compatible with that domain.

![List · Range · On open](./assets/controls.svg)

3. Set **Value when workbook opens** to a field returning one compatible value, such as `{ FIXED : MAX([Date]) }` for a date parameter. The opening calculation must be independent of the view.

4. Configure the list separately with **When the workbook opens** and a source field. Reopening or refreshing the data source re-queries dynamic values. The initial value must belong to the refreshed domain.
