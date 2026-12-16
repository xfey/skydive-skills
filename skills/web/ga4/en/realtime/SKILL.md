---
name: ga4-realtime
title: "Realtime overview and user snapshots"
description: "Check incoming traffic and distinguish a random user snapshot from a selected debug device."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Realtime overview", "Realtime overview and user snapshots"]
sources:
  - title: "Realtime report"
    url: "https://support.google.com/analytics/answer/9271392?hl=en"
  - title: "Monitor events in DebugView"
    url: "https://support.google.com/analytics/answer/7201382?hl=en"
---

# Realtime overview and user snapshots

**Reports → Realtime overview**

1. Open **Realtime** from Reports. Compare active users in the last 5 and 30 minutes. The per-minute display rolls forward independently of standard report dates.

2. Use **Add comparison** to narrow the platform or stream where available. Trigger a distinctive event and look for its name under **Event count by Event name**.

3. Click the event to inspect available parameters. Check the separate key events card to see whether a new designation has propagated.

![Last 5 min → Active users → Recent arrival · Last 30 min → Events by name → Rolling activity · User snapshot → One visitor → Device and events](./assets/realtime.svg)

4. Click **View user snapshot**. Use the arrows on the first card to move between users and inspect the device, recent activity and user properties.

5. A snapshot is sampled from active users. To follow one test browser connect Tag Assistant and choose **Admin → Data display → DebugView → Debug device**. Use processed reports for attribution.
