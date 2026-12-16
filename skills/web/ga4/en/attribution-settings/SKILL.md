---
name: ga4-attribution-settings
title: "Reporting attribution and lookback windows"
description: "Control eligible touchpoints and distinguish retroactive model changes from future windows."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advertising & Links", "Events", "Attribution settings"]
sources:
  - title: "Select attribution settings"
    url: "https://support.google.com/analytics/answer/10597962?hl=en"
---

# Reporting attribution and lookback windows

**Admin → Data display → Events → Attribution settings**

1. Select the property with Editor access. In layouts with a standalone entry, open **Admin → Data display → Attribution settings** directly.

2. Choose **Reporting attribution model**. Changes affect historical and future key event reporting with event-scoped Source, Medium and Campaign dimensions.

3. First user and Session dimensions keep their own attribution. Check **Channels that can receive credit** separately for linked advertising conversions.

![Acquisition → first_visit · first_open → 7 or 30 days · Other key events → purchase → 30, 60 or 90 days · New window → Future events → No backfill](./assets/attribution-settings.svg)

4. Under **Key event lookback window**, acquisition events `first_visit` and `first_open` default to 30 days with a 7-day alternative. Other key events default to 90 days with 30 or 60 available.

5. **Save**. A touchpoint 45 days earlier is eligible under 60 days and outside 30 days. Window edits apply prospectively. Check linked Google Ads conversion settings for Ads-specific windows.
