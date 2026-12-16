---
name: ga4-landing-page
title: "Landing pages and session sources"
description: "Identify entry URLs and evaluate downstream outcomes by channel."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Engagement", "Landing page"]
sources:
  - title: "Landing page report"
    url: "https://support.google.com/analytics/answer/12931766?hl=en"
  - title: "Pages and screens report"
    url: "https://support.google.com/analytics/answer/12926732?hl=en"
---

# Landing pages and session sources

**Reports → Engagement → Landing page**

1. Each web session with a page view is grouped by its first page view. A returning visitor can contribute to several landing pages across sessions.

2. Search the first column for the path. Check query strings before combining rows that differ only by URL parameters.

3. Click **+** next to Landing page, search for **Session source / medium** and select it. The secondary dimension splits each entry URL by acquisition channel.

![First view → /guide → Landing page · Later view → /plans → Same session · Outcome → sign_up → Attributed to entry](./assets/landing-page.svg)

4. Select an outcome under **Key events**. A signup on a later page can appear under the session’s entry page. Use **Pages and screens** for where it happened.

5. For `(not set)` check whether sessions contain a `page_view`. A standalone event can start a session without supplying a landing page.
