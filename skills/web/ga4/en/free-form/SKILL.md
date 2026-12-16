---
name: ga4-free-form
title: "Free-form tables and tab settings"
description: "Import fields into Variables and arrange a cross-tab with local filters."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Free form", "Variables / Tab settings"]
sources:
  - title: "Free-form exploration"
    url: "https://support.google.com/analytics/answer/9327972?hl=en"
  - title: "Get started with Explorations"
    url: "https://support.google.com/analytics/answer/7579450?hl=en"
---

# Free-form tables and tab settings

**Explore → Free form → Variables / Tab settings**

1. Set the date in **Variables**. Use **+** beside Dimensions to select Country and Device category, then **Import**. Import Sessions from Metrics separately.

2. Variables are available throughout the exploration. **Tab settings** (also labeled **Settings**) assigns them to the active tab. Importing alone leaves the canvas unchanged.

3. Select **Table**. Drag Country to **Rows**, Device category to **Columns** and Sessions to **Values**. Click a metric header to sort.

![Rows → Country → Japan · Columns → Device category → Mobile · Values → Sessions → 240](./assets/free-form.svg)

4. Set **Start row**, **Show rows** and **Cell type** (bars, plain text or heat map). Nest rows for a hierarchy. Tables accept up to five row dimensions, two column dimensions and ten metrics.

5. Drag a dimension to **Filters**, choose the operator and value and **Apply**. Multiple filters use AND. Duplicate the tab to retain an unfiltered view.
