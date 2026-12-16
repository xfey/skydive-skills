---
name: ga4-funnel-diagnostics
title: "Trended funnels, elapsed time and next actions"
description: "Locate a drop-off by date and inspect what users did immediately after each step."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Tab settings", "Visualization"]
sources:
  - title: "Funnel exploration"
    url: "https://support.google.com/analytics/answer/9327974?hl=en"
---

# Trended funnels, elapsed time and next actions

**Explore → Funnel exploration → Tab settings → Visualization**

1. Define ordered **Steps** first. Use **Standard funnel** for counts. In a closed funnel with 100 → 60 → 30 users, the second transition loses 30 of 60.

2. Choose **Trended funnel** and select an individual step above the plot to isolate when its volume changed.

3. Add Device category under **Breakdown**. A user keeps the value from their first qualifying entry even after changing devices.

![Reached A → 100 users → Starting base · Reached B → 60 users → 40% drop-off · Reached C → 30 users → 50% drop-off](./assets/funnel-diagnostics.svg)

4. Turn on **Show elapsed time**. The mean interval uses users reaching the current step. Those who abandoned before it contribute no duration.

5. Set **Next action** to Event name and hover a bar to see the top five. With page titles, no next action can mean the title stayed the same.
