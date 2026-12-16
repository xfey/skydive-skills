---
name: ga4-sequence-audience
title: "Sequence segments and audience creation"
description: "Require ordered steps within a time limit and reuse the user rule for ongoing membership."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "User segment", "Add sequence"]
sources:
  - title: "Segment builder"
    url: "https://support.google.com/analytics/answer/9304353?hl=en"
  - title: "Apply segments and filters, and view users"
    url: "https://support.google.com/analytics/answer/9328518?hl=en"
  - title: "Create, edit, and archive audiences"
    url: "https://support.google.com/analytics/answer/9267572?hl=en"
---

# Sequence segments and audience creation

**Explore → Variables → Segments → + → Create a new segment → User segment → Add sequence**

1. Choose **Across all sessions** or **Within the same session**. Sequence conditions are available for user segments. Plain AND conditions do not impose order.

2. Set the first event, then **Add step**. **Directly followed by** requires adjacency. **Indirectly followed by** allows intervening events such as `scroll`.

3. Use the clock for a step deadline or the sequence time constraint for the full journey. Apply the segment and check the date range used for evaluation.

![Step 1 → view_item → Start timer · Intervening event → scroll → Indirect allowed · Step 2 → add_to_cart → Within 10 min](./assets/sequence-audience.svg)

4. Choose **Build an audience** in the segment panel. From a table, right-click a cell and choose **Create segment from selection** to open the same control. Review the transferred rules, name the audience, set membership duration and save with Marketer or higher access.

5. **Save to property** shares a segment definition. Audience membership instead updates over time and expires. Its current size can differ from a historical segment.
