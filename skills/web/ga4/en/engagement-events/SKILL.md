---
name: ga4-engagement-events
title: "Event frequency and page or screen views"
description: "Trace repeat activity and isolate an interaction by page path."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Engagement", "Events / Pages and screens"]
sources:
  - title: "Events report"
    url: "https://support.google.com/analytics/answer/12926615?hl=en"
  - title: "Pages and screens report"
    url: "https://support.google.com/analytics/answer/12926732?hl=en"
---

# Event frequency and page or screen views

**Reports → Engagement → Events / Pages and screens**

1. Open **Events**. Search the **Event name** column for an exact identifier such as `file_download`. Click its row to open the event detail cards.

2. Compare **Event count** with **Total users**. Six occurrences across four users include repeats. Select one Key event in the column menu where available.

3. For content, open **Pages and screens** and switch the first column from titles to **Page path and screen class** to separate reused titles.

![Event name → file_download → 6 events · Total users → Distinct visitors → 4 users · Page path → /docs → Filtered context](./assets/engagement-events.svg)

4. Use **+ Add filter** for a path and pick an event in the **Event count** dropdown. The count reflects that interaction on the filtered content.

5. **Views** includes repeated views anywhere in a visit. Use **Landing page** when only the first page of each session matters. Newly collected events may take a day to appear.
