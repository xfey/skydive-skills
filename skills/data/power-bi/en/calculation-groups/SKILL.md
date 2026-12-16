---
name: power-bi-calculation-groups
title: "Calculation groups and dynamic format strings"
description: "Apply a reusable time transformation to explicit measures and format each item independently."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Calculation group", "Calculation items", "SELECTEDMEASURE", "Dynamic format string"]
sources:
  - title: "Create calculation groups | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/calculation-groups"
  - title: "Work with Model explorer | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/model-explorer"
  - title: "Create dynamic format strings for measures | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-dynamic-format-strings"
---

# Calculation groups and dynamic format strings

A calculation item rewrites the selected measure in its current filter context.

1. In **Model view** choose **Calculation group** on the ribbon. Accept **Discourage implicit measures** when prompted. Use explicit measures for the values.

2. In **Model explorer** name the first item and enter `SELECTEDMEASURE()` for an unchanged baseline. Right-click the group → **New calculation item**.

![One measure across three items](./assets/controls.svg)

3. With a related date table, use `CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Date'[Date]))` for the prior year.

4. For growth use `VAR PY = CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Date'[Date])) RETURN DIVIDE(SELECTEDMEASURE()-PY, PY)`. In **Properties** enable **Dynamic format string** and enter `"0.0%"`.

5. Put the group column on matrix columns and measures in values. With multiple groups set precedence in Model explorer. Higher precedence is applied first.
