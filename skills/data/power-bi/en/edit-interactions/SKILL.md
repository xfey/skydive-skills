---
name: power-bi-edit-interactions
title: "Edit interactions by source and target"
description: "Assign filter, highlight or no response separately for each directed visual pair."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Edit interactions", "Cross-filter", "Cross-highlight"]
sources:
  - title: "Change how visuals interact in a Power BI report | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/service-reports-visual-interactions"
  - title: "Slicers overview in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers"
---

# Edit interactions by source and target

Each source has its own outgoing settings. Reversing the selection can produce a different result.

1. Select the source chart or slicer → **Format → Edit interactions**. Icons appear over the other visuals on the page.

2. Choose **Filter** on a target to evaluate it using the selected subset. Unmatched categories may disappear.

![One selection, three target responses](./assets/controls.svg)

3. **Highlight** keeps the original totals visible and accents the matching portion. Only compatible visual pairs offer this option.

4. Use **None** for an independent comparison. Page filters and other sources can still affect that target.

5. Select the former target to configure the reverse direction. Drill behavior has a separate **Format → Apply drill down filters to → Entire page** setting.
