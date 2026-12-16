---
name: ga4-data-deletion
title: "Data deletion requests and cancellation window"
description: "Limit a deletion to specific fields and preview its effect before the grace period closes."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Data deletion requests", "Schedule data deletion request"]
sources:
  - title: "Data-deletion requests"
    url: "https://support.google.com/analytics/answer/9940393?hl=en"
---

# Data deletion requests and cancellation window

**Admin → Data collection and modification → Data deletion requests → Schedule data deletion request**

1. **Completed deletion is irreversible.** An Editor can select registered parameters on specific events, parameters across events or selected user properties. Deleting every parameter also removes event names.

2. Set start and end dates in the property time zone. Data must be more than 12 days old to be deleted. Fix the collecting tag separately to prevent recurrence.

3. Choose the event names and fields. If available use the text condition to narrow matching values. Recheck the selected scope before clicking **Schedule request**.

![Schedule → Fields + dates → Property time · First 7 days → Preview → Can cancel · Day 8 onward → Processing → Irreversible](./assets/data-deletion.svg)

4. During the first seven days open the request details to cancel. Reports and explorations already omit affected values for preview. Missing rows alone do not prove completion.

5. From day eight cancellation is unavailable. Processing can take 7–63 days. Check the request status and handle previously exported copies separately.
