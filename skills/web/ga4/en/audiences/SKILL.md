---
name: ga4-audiences
title: "Audience membership and exclusion groups"
description: "Set the condition scope, exclusion policy and duration for a rolling audience."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "New audience", "Create a custom audience"]
sources:
  - title: "Create, edit, and archive audiences"
    url: "https://support.google.com/analytics/answer/9267572?hl=en"
---

# Audience membership and exclusion groups

**Admin → Data display → Audiences → New audience → Create a custom audience**

1. Click **Add new condition**. Choose a dimension, metric or event. Set evaluation across all sessions, within one session or within one event.

2. Use a condition group for combined requirements or **Add sequence to include** for ordered behavior. Check the estimated size in the summary.

3. Choose **Add group to exclude** for disqualifying behavior. Temporary exclusion permits a return when conditions clear. Permanent exclusion blocks later reentry.

![Include → add_to_cart → Enter audience · Exclude → purchase → Remove buyer · Duration → 30 days → Expire or renew](./assets/audiences.svg)

4. Set **Membership duration** up to 540 days. Qualifying activity resets the duration. A short window suits recent behavior.

5. Name and **Save**. Allow 24–48 hours for population. For different membership rules duplicate the audience and change the copy. Archiving the original is permanent.
