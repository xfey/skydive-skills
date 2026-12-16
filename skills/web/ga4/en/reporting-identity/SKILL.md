---
name: ga4-reporting-identity
title: "Blended, observed and device-based reporting"
description: "Compare identity methods and determine whether a privacy threshold still applies."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Reporting identity", "User-ID"]
sources:
  - title: "Reporting identity"
    url: "https://support.google.com/analytics/answer/10976610?hl=en"
  - title: "About data thresholds"
    url: "https://support.google.com/analytics/answer/9383630?hl=en"
---

# Blended, observed and device-based reporting

**Admin → Data display → Reporting identity**

1. Record the current option before a comparison. **Save** changes reporting across the property. Collection and processing stay intact and the selection is reversible.

2. **Blended** tries User-ID, then device ID, then eligible modeled data. Modeling depends on sufficient observed data and consent-mode eligibility.

3. **Observed** uses User-ID and falls back to device ID. Compare it with Blended to isolate the effect of modeling on active users.

![Blended → User-ID → Device ID → Then modeling · Observed → User-ID → Device → No modeling · Device-based → Device ID only → Ignores User-ID](./assets/reporting-identity.svg)

4. Expand **Show all** if needed. **Device-based** uses the web client ID or app instance ID alone. One signed-in person on two devices can count twice.

5. Reopen the same dates and check the data-quality message. Device-based can change counts but cannot guarantee disclosure of thresholded rows. Widen the range or remove demographic detail.
