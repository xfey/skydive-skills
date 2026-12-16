---
name: ga4-predictive-audiences
title: "Predictive audiences and model eligibility"
description: "Choose an eligible prediction template and diagnose unavailable purchase or churn estimates."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "Suggested audiences", "Predictive"]
sources:
  - title: "Predictive audiences"
    url: "https://support.google.com/analytics/answer/9805833?hl=en"
  - title: "Predictive metrics"
    url: "https://support.google.com/analytics/answer/9846734?hl=en"
---

# Predictive audiences and model eligibility

**Admin → Data display → Audiences → New audience → Suggested audiences → Predictive**

1. Choose a template labeled **Ready to use**. A disabled template indicates that its underlying model lacks eligibility.

2. Purchase probability forecasts the next seven days for users active in the past 28 days. Churn probability estimates seven-day inactivity for recently active users.

3. For purchase predictions verify `purchase` or `in_app_purchase`, including `value` and `currency`. Predicted revenue looks forward 28 days.

![Purchase → Active in past 28d → Next 7 days · Churn → Active in past 7d → Next 7 days · Revenue → Active in past 28d → Next 28 days](./assets/predictive-audiences.svg)

4. A seven-day period in the last 28 days needs at least 1,000 returning users meeting the relevant condition and 1,000 who did not. Model quality must also hold.

5. Review the prediction range, exclusions and membership duration, then **Save**. Predictions refresh daily when eligible. Users without a prediction can fall outside the audience.
