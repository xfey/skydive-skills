---
name: ga4-user-lifetime
title: "User lifetime, acquisition and percentiles"
description: "Compare lifetime value distributions for users active in a selected window."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Template gallery", "User lifetime"]
sources:
  - title: "User lifetime"
    url: "https://support.google.com/analytics/answer/9947257?hl=en"
---

# User lifetime, acquisition and percentiles

**Explore → Template gallery → User lifetime**

1. Set the start date in **Variables**. The end date is fixed to yesterday. The window selects users who were active during it.

2. Lifetime metrics for those users can include activity before the start date. A shorter range changes the population and can still include old purchases.

3. Add a first-user source or campaign dimension to rows. Import lifetime revenue or engagement metrics and add them to **Values**.

![Before range → Earlier revenue → Included · Active window → Select users → Ends yesterday · Lifetime value → Median vs P90 → Compare spread](./assets/user-lifetime.svg)

4. Compare total and average with the 50th and 90th percentiles. A high mean alongside a low median suggests that a minority accounts for much of the value.

5. Check the quality indicator for sampling above one million users on standard properties. Check reporting identity before comparing signed-in activity with device-level totals.
