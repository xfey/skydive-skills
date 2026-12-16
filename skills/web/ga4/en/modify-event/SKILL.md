---
name: ga4-modify-event
title: "Modify event names, parameters and rule order"
description: "Correct incoming events in place and control which changes later rules receive."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Events", "Modify event"]
sources:
  - title: "Rename and generate new events"
    url: "https://support.google.com/analytics/answer/10085872?hl=en"
---

# Modify event names, parameters and rule order

**Admin → Data display → Events → Modify event → Create**

1. Choose the stream when prompted. Enter a **Modification name** for the rule. This label never becomes the collected event name.

2. Under **Matching conditions** set `event_name` **equals** `pub_article`. Narrow the match with another parameter if only a subset needs correction.

3. Under **Modify parameters**, set `event_name` to `publish_article`. Incoming matches now use the new name alone. Update dependent key events and audiences.

![Incoming → pub_article → level_name · Modify → event_name → level_name · Result → publish_article → lvl_name](./assets/modify-event.svg)

4. To rename a parameter, set `lvl_name` to `[[level_name]]`, then remove the old key by leaving its new value blank. Save the rule.

5. Use **Reorder → Apply**. Modifications run in list order before event creation rules. Match later rules against the updated name.

6. Changes apply to future data. This editor cannot rewrite server-to-server Measurement Protocol events or match individual fields inside `items`.
