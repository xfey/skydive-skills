---
name: ga4-custom-dimensions
title: "Event, user and item custom dimensions"
description: "Expose collected parameters and user properties as selectable report fields."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Custom dimensions", "Create custom dimension", "form_id", "items"]
sources:
  - title: "Create event-scoped custom dimensions"
    url: "https://support.google.com/analytics/answer/14239696?hl=en"
  - title: "Create user-scoped custom dimensions"
    url: "https://support.google.com/analytics/answer/14239618?hl=en"
  - title: "Create item-scoped custom dimensions"
    url: "https://support.google.com/analytics/answer/14239695?hl=en"
---

# Event, user and item custom dimensions

**Admin → Data display → Custom definitions → Custom dimensions → Create custom dimension**

1. Check a recent event in **Admin → Data display → DebugView**. Registration exposes a field for reporting. The tag or SDK must already supply its value.

2. Enter a readable **Dimension name**. For **Scope → Event**, select or type the exact case-sensitive **Event parameter**, e.g. `form_id`. One definition covers events sharing that key.

3. For **User**, select the **User property** such as `member_tier`. For **Item**, select the **Item parameter** inside each `items` entry, e.g. `item_color`.

![Event → form_id → Per submission · User → member_tier → User property · Item → item_color → Inside items](./assets/custom-dimensions.svg)

4. **Save**. Scope and source key are fixed after creation. Allow 24–48 hours for new data, then use **Explore → Variables → Dimensions → + → Custom → Import**.

5. Use item metrics for item fields. Avoid unique IDs as dimensions. High cardinality can collapse rows into `(other)`. Historical parameter values do not backfill.
