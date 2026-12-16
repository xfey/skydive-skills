---
name: ga4-custom-insights
title: "Custom insights and anomaly alerts"
description: "Evaluate a fixed threshold or an unexpected change and notify property users."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Report Tools", "Insights", "View all insights"]
sources:
  - title: "Analytics Insights"
    url: "https://support.google.com/analytics/answer/9443595?hl=en"
---

# Custom insights and anomaly alerts

**Home → Insights → View all insights → Create**

1. Editors and Administrators can create custom insights. Review automated findings first. For a suggested rule use **Review and create**. For your own conditions choose **Create new**.

2. Set **Evaluation frequency**. Hourly evaluation supports web data only. Choose daily, weekly or monthly for app events.

3. Set the segment and metric. For a fixed threshold choose a percentage decrease, e.g. a drop greater than 20%. Check the comparison period.

![Frequency → Daily → Web or app · Condition → Sessions → Has anomaly · Delivery → Insights card → Optional email](./assets/custom-insights.svg)

4. Choose **Has anomaly** for a model-detected change. Analytics supplies the expected range. No numeric cutoff is required.

5. Name the insight, select notification recipients and create it. **View all insights → Manage** controls email delivery and deletion. Each property allows 50 custom insights.
