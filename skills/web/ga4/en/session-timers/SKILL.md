---
name: ga4-session-timers
title: "Session timeout and engaged session timer"
description: "Separate idle gaps that start new sessions from the time threshold for engagement."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Configure tag settings", "Adjust session timeout", "session_start", "engagement_time_msec"]
sources:
  - title: "Configure your Google tag settings"
    url: "https://support.google.com/analytics/answer/12131703?hl=en"
  - title: "Session"
    url: "https://support.google.com/analytics/answer/12798876?hl=en"
  - title: "Engagement rate and bounce rate"
    url: "https://support.google.com/analytics/answer/12195621?hl=en"
---

# Session timeout and engaged session timer

**Admin → Data collection and modification → Data streams → Web → Select stream → Configure tag settings → Show all → Adjust session timeout**

1. Open the web stream’s Google tag settings. **Adjust session timeout** sets the hours and minutes of inactivity before a new interaction starts another session.

2. The default is 30 minutes and the maximum is 7 hours 55 minutes. A 40-minute pause splits a visit at that setting. A 60-minute timeout keeps it together. Continuous activity can extend a session.

3. Use **Adjust timer for engaged sessions** to set seconds separately. The default time test is longer than 10 seconds.

![Inactivity → 30 min default → Next session · Engagement → Over 10 s → Engaged session · Other routes → Key event or 2 views → Engaged session](./assets/session-timers.svg)

4. A key event or at least two page or screen views also qualifies a session, even below the time limit. Raising the timer leaves these two routes intact.

5. Click **Save**. In **Reports → Acquisition → Traffic acquisition** compare Sessions and Engaged sessions. Engagement rate divides engaged sessions by sessions.
