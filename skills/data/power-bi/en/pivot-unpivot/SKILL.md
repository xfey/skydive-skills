---
name: power-bi-pivot-unpivot
title: "Pivot, unpivot and changing column sets"
description: "Turn headers into attribute rows and resolve duplicate cells on the way back."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Unpivot Other Columns", "Pivot Column"]
sources:
  - title: "Unpivot columns | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/unpivot-column"
  - title: "Pivot columns | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/pivot-columns"
  - title: "Query overview in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview"
---

# Pivot, unpivot and changing column sets

Long tables keep changing attribute names in a column that can drive axes and slicers.

1. In Power Query Editor select value columns with `Ctrl` and choose **Transform → Unpivot Columns**. Rename **Attribute** and **Value** and set their types.

2. For a stable key and changing headers, right-click the key columns → **Unpivot Other Columns**. Newly arriving non-key columns join the transformation.

![One key, two attributes](./assets/controls.svg)

3. To freeze the value list use **Unpivot Only Selected Columns** (M function `Table.Unpivot`). Null cells yield no attribute row.

4. To reverse, select the attribute column → **Transform → Pivot Column**. Set **Values Column**. All remaining columns identify output rows.

5. Use **Advanced options → Don't aggregate** for a unique value per cell. Otherwise pick an aggregation or add the missing key to retain detail.
