---
name: ga4-visualizations
title: "Free-form charts and breakdowns"
description: "Switch chart types and remap dimensions, axis metrics and time intervals."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Tab settings", "Visualization"]
sources:
  - title: "Free-form exploration"
    url: "https://support.google.com/analytics/answer/9327972?hl=en"
  - title: "Get started with Explorations"
    url: "https://support.google.com/analytics/answer/7579450?hl=en"
---

# Free-form charts and breakdowns

**Explore → Free form → Tab settings → Visualization**

1. Import dimensions and metrics with **Variables → +**. Duplicate the tab before switching visualizations to preserve the original field arrangement.

2. Use **Table** for multiple metrics. For **Bar chart** rank categories. For **Donut chart** compare shares. Assign a category to **Breakdown** and a metric to **Values**.

3. In **Line chart** set **Granularity** and lines per dimension. For anomaly detection, a longer training period uses more prior history and higher sensitivity flags more points.

![Line → Day × Channel → Sessions · Scatter → Users × Revenue → One dot per source · Geo map → Country → Active users](./assets/visualizations.svg)

4. For **Scatter plot** put two metrics on X and Y and a dimension in Breakdown. Each point represents a dimension value, such as one source.

5. For **Geo map** use a geographic breakdown such as Country and one value. Check the point limit and filters before interpreting an absent region.
