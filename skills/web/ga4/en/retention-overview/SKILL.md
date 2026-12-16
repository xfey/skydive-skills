---
name: ga4-retention-overview
title: "Retention overview and return cohorts"
description: "Read day-based retention curves separately from engagement among returning users."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Retention", "Retention overview"]
sources:
  - title: "Retention overview report"
    url: "https://support.google.com/analytics/answer/11004084?hl=en"
  - title: "Life cycle collection"
    url: "https://support.google.com/analytics/answer/12924233?hl=en"
---

# Retention overview and return cohorts

**Reports → Retention → Retention overview**

1. Set the acquisition date range. Read **New users** alongside **Returning users**. A first visit and a later return can both fall in the selected period.

2. On **User retention by cohort** compare Day 1, Day 7 and Day 30 for users acquired together. These measure return on the specified day.

3. Hover the retention curve. Day 0 is the initial population. Twelve of the original hundred returning on Day 7 gives 12%, even if they skipped Day 1.

![Day 0 → 100 new users → Baseline · Day 1 → 24 return → 24% · Day 7 → 12 return → 12%](./assets/retention-overview.svg)

4. Compare **User engagement by cohort** separately. Longer engagement among the people who return can accompany falling retention.

5. Compare only cohorts old enough to have reached the chosen day. For a return defined by purchase, open **Explore → Cohort exploration** and set the return criterion.
