---
name: ga4-segment-scopes
title: "User, session and event segments"
description: "Control which surrounding interactions survive the same condition."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "Segments", "Create a new segment"]
sources:
  - title: "Segment builder"
    url: "https://support.google.com/analytics/answer/9304353?hl=en"
  - title: "Free-form exploration"
    url: "https://support.google.com/analytics/answer/9327972?hl=en"
---

# User, session and event segments

**Explore → Free form → Variables → Segments → + → Create a new segment**

1. Pick the segment type before adding the condition `event_name = purchase`. The type determines which records remain inside the exploration date range.

2. **User segment** includes activity of qualifying users, including their visits without purchases. Use it for buyer behavior across sessions.

3. **Session segment** keeps sessions containing a purchase. Earlier page views from those sessions still count.

![User segment → Buyer → All their visits · Session segment → Buying visit → All its events · Event segment → purchase → Matching hits only](./assets/segment-scopes.svg)

4. **Event segment** keeps just matching events. Use event parameters to narrow it, such as `currency = EUR` on that same event.

5. Review the estimate, name and **Apply**. Drag segments to **Segment comparisons** for up to four side-by-side groups. A tab filter further restricts every group.
