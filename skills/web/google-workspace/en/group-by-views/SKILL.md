---
name: gws-group-by-views
title: "Group by views and column summaries"
description: "Group table records in place, change each summary and save a reusable view."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Group by view", "Aggregation"]
sources:
  - title: "Use tables in Google Sheets"
    url: "https://support.google.com/docs/answer/14239833?hl=en"
---

# Group by views and column summaries

**Sheets → table → Views → Create group by view**

- For a plain range first use **Format → Convert to table**. Grouping here uses the table’s column headers.

- Choose the category column, or open its header arrow and choose **Group by column**. Rows with the same field value appear together.

- Use the dropdown in a category row to change a column’s aggregation. Choose **Sum** for amounts and **Average** for rates.

![Group / Rows / Sum / Average · A / 2 / 12 / 6 · B / 3 / 21 / 7 · C / 1 / 9 / 9](./assets/diagram.svg)

- Compare **Count** with **Filled** and **Empty** to distinguish group size from completeness. Check each column’s automatic summary when creating the view.

- **Views → View options → Refresh view** regroups changed data. Hide group summaries from the same menu to see just the records.

- New views start as temporary. Editors can choose **Save view** before reloading, then reopen by name from the table menu. Other people’s active views stay unchanged.
