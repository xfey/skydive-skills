---
name: ga4-create-event
title: "Create an event from matching interactions"
description: "Derive a second event from selected page views while retaining the original signal."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Create event", "Create without code"]
sources:
  - title: "Tutorial: Set up a key event"
    url: "https://support.google.com/analytics/answer/12966437?hl=en"
  - title: "Rename and generate new events"
    url: "https://support.google.com/analytics/answer/10085872?hl=en"
---

# Create an event from matching interactions

**Admin → Data display → Events → Create event → Create without code**

1. Enter a new name such as `generate_lead`, choose the web stream and select `page_view` as the trigger. Check whether a tag already sends that name.

2. In the URL rule choose **contains** and enter `/thanks`. For more precision open the expanded matching controls and combine `event_name equals page_view` with a condition on `page_location`.

3. All **Matching conditions** must hold on one event. A second visit or reload can qualify again. A confirmation page alone cannot deduplicate leads.

![Input → page_view → All pages · Match both → page_location → contains /thanks · Output → page_view → + generate_lead](./assets/create-event.svg)

4. In the detailed editor leave **Copy parameters from the source event** enabled to retain context. Add or replace individual parameters under **Modify parameters**.

5. Click **Create**. After propagation check both names in **Reports → Realtime overview**. The rule leaves historical data untouched. Mark only the derived event as a key event to count qualifying views.
