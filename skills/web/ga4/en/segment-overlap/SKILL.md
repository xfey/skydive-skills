---
name: ga4-segment-overlap
title: "Segment overlap and exclusive intersections"
description: "Read a Venn diagram and turn an intersecting group into a reusable user segment."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "Template gallery", "Segment overlap"]
sources:
  - title: "Segment overlap"
    url: "https://support.google.com/analytics/answer/9328055?hl=en"
---

# Segment overlap and exclusive intersections

**Explore → Template gallery → Segment overlap**

1. Create or import user segments in **Variables**. Drag up to three into **Segment comparisons**. Use the same date range for all circles.

2. Hover inside an isolated region for its **exclusive** count. Hover the overlap to see users meeting both conditions. With three circles, the central intersection is distinct.

3. Hover the border for an **inclusive** count. If 60 users are mobile only and 20 are mobile buyers, the mobile border reports 80.

![A only → Mobile → 60 users · A ∩ B → Both → 20 users · B only → Buyers → 30 users](./assets/segment-overlap.svg)

4. Add Country under **Breakdown** and a metric under **Values** to inspect the table. Filters affect both the table and diagram.

5. Right-click a region or table cell to create a segment from the selection. Check the included and excluded groups before applying it to another tab.
