---
name: ga4-cohort-exploration
title: "Cohort inclusion and return calculations"
description: "Compare standard, rolling and cumulative return criteria by acquisition week."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Template gallery", "Cohort exploration"]
sources:
  - title: "Cohort exploration"
    url: "https://support.google.com/analytics/answer/9670133?hl=en"
---

# Cohort inclusion and return calculations

**Explore → Template gallery → Cohort exploration**

1. In **Cohort inclusion** choose **First touch** to group users by acquisition date. Choose an event instead to group them by that activity.

2. Set **Return criteria**, e.g. `purchase`. Set **Cohort granularity** to daily, weekly or monthly. Rows are entry periods and columns measure time since entry.

3. **Standard** counts qualifying activity in that interval. A user who skipped week two can still qualify in week three.

![Week 3 → Standard → Return in W3 · Week 3 → Rolling → W1 + W2 + W3 · Week 3 → Cumulative → W1 or W2 or W3](./assets/cohort-exploration.svg)

4. **Rolling** requires the return condition in every interval through the selected one. **Cumulative** counts users satisfying it in any interval up to that point.

5. Use **Values** for active users and **Breakdown** for a grouping field. Compare equal-age columns and leave future cells out. Cohorts use device data even with User-ID enabled.
