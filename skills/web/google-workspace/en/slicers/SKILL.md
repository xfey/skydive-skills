---
name: gws-slicers
title: "Slicers for charts and pivot tables"
description: "Filter several visual summaries from one control and set the initial selection for other viewers."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Slicers", "Pivot tables"]
sources:
  - title: "Filter charts and tables with Slicers"
    url: "https://support.google.com/docs/answer/9245556?hl=en"
---

# Slicers for charts and pivot tables

**Sheets → select chart or pivot table → Data → Add a slicer**

- In the sidebar check **Data range**, including headers, then select the **Column** the slicer should control.

- Click the slicer’s filter icon. **Filter by values** includes checked items. **Filter by condition** evaluates a rule such as a numeric threshold.

- The selection applies to charts and pivot tables on this sheet using the same dataset. A separate `SUM` formula over that range remains unchanged.

![Same-range chart → Filtered · Same-range pivot → Filtered · SUM(A2:A50) → Unchanged](./assets/diagram.svg)

- Add another slicer for a second column. Give both controls exactly the same source range so they filter the same records.

- **More → Edit slicer** changes the range, column or title. Anyone with access can adjust the filter, while adding or removing a slicer requires editing rights.

- By default selections are private and unsaved. **More → Set current filters as default** saves the starting selection for everyone.
