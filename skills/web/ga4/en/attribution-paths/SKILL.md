---
name: ga4-attribution-paths
title: "Key event attribution paths and touchpoints"
description: "Separate channels that initiate, assist and close paths to a key event."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advertising & Links", "Key events", "Key event attribution paths"]
sources:
  - title: "Key events attribution paths report"
    url: "https://support.google.com/analytics/answer/10595568?hl=en"
  - title: "Get started with advertising"
    url: "https://support.google.com/analytics/answer/10607798?hl=en"
---

# Key event attribution paths and touchpoints

**Advertising → Key events → Key event attribution paths**

1. Advertising reports require a linked advertising product. In the attribution layout open **Attribution → Attribution paths**. Select the key event and date range above the chart.

2. Change the primary dimension from channel group to Source, Medium or Campaign. Use the path-length control to include at least two touchpoints for assisted paths.

3. Inspect early, mid and late touchpoints. A four-touch path divides 1 / 2 / 1 by position. A single interaction falls entirely in the late group.

![Early → Search → First 25% · Mid → Social → Email → Middle 50% · Late → Paid Search → Last 25%](./assets/attribution-paths.svg)

4. Choose a model for the visualization. Position shares describe the path’s order. Assigned credit depends on the model and can be fractional.

5. In the table inspect the touchpoint sequence, purchase revenue, days to key event and touchpoint count. Compare long paths using the same selected outcome.
