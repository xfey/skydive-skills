---
name: ga4-developer-traffic
title: "Developer traffic and debug exclusions"
description: "Keep DebugView usable while removing debug sessions from production reporting."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Create filter", "Developer traffic", "debug_mode"]
sources:
  - title: "Filter out developer traffic"
    url: "https://support.google.com/analytics/answer/13296662?hl=en"
  - title: "Monitor events in DebugView"
    url: "https://support.google.com/analytics/answer/7201382?hl=en"
---

# Developer traffic and debug exclusions

**Admin → Data collection and modification → Data filters → Create filter → Developer traffic**

1. Select **Exclude** and name the filter. It targets debug-mode traffic across the property. IP address rules belong to the separate internal traffic filter.

2. Choose **Testing → Create**. Connect one browser with Tag Assistant and leave another outside preview mode. Generate the same event in both.

3. Open **Admin → Data display → DebugView** and select the debug device. Verify the event there before judging delayed report data.

![Debug enabled → debug_mode → DebugView · Testing → Filter name → Data retained · Active exclusion → DebugView stays → Reports lose hits](./assets/developer-traffic.svg)

4. Allow 24–36 hours. In **Explore → Free form** use **Test data filter name** and **Event name** as rows and **Event count** as values. Check that the normal visit escapes the rule.

5. Switch to **Active** only for the intended matches. DebugView remains available, but excluded production data is permanently lost. **Inactive** affects future traffic only.
