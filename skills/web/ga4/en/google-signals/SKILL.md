---
name: ga4-google-signals
title: "Google signals and regional collection"
description: "Control regional signals collection and diagnose missing demographics."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Data collection", "Google signals data collection"]
sources:
  - title: "Activate Google signals for Google Analytics properties"
    url: "https://support.google.com/analytics/answer/9445345?hl=en"
  - title: "About data thresholds"
    url: "https://support.google.com/analytics/answer/9383630?hl=en"
---

# Google signals and regional collection

**Admin → Data collection and modification → Data collection → Google signals data collection**

1. An Editor can switch on **Enable Google signals data collection**. It uses eligible data from signed-in Google users with ads personalization enabled.

2. Review regional controls. Initial activation covers all regions. Open the region selector, turn off excluded regions and click **Apply**.

3. Collection and ad personalization are separate decisions. Review the property’s ads personalization settings before using audiences in a linked product.

![Google user → Signed in → Ads personalization · Region → Collection enabled → Eligible data · Reports → Demographics → Thresholds apply](./assets/google-signals.svg)

4. In **Reports → User attributes → Demographic details** select Age or Gender. Open the quality indicator if rows disappear. Small groups can be withheld even with signals active.

5. Use a longer period or broader grouping. The Google signals setting is separate from the User-ID, device ID and modeling choices under **Reporting identity**.
