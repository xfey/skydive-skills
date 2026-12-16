---
name: ga4-content-groups
title: "Content groups in Pages and screens"
description: "Roll up URLs by section using the built-in content_group parameter."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Reports", "Pages and screens", "Content group", "content_group"]
sources:
  - title: "Create content groups"
    url: "https://support.google.com/analytics/answer/11523339?hl=en"
  - title: "Pages and screens report"
    url: "https://support.google.com/analytics/answer/12926732?hl=en"
---

# Content groups in Pages and screens

**Reports → Engagement → Pages and screens → Content group**

1. Open the first column dropdown and select **Content group**. The dimension reads the `content_group` parameter. GA4 has no URL rule editor for populating it here.

2. For a website, set that parameter on the Google tag before the page view fires. The built-in dimension needs no custom registration.

3. In Google Tag Manager use **Variables → New → RegEx Table**, input **Page Path**. Map `^/docs/.*` to a stable label and supply a fallback.

![/docs/a → content_group → Docs · /docs/b → content_group → Docs · /news/a → content_group → News](./assets/content-groups.svg)

4. Use that variable as the tag’s `content_group` value. Preview two URLs and inspect **DebugView → page_view** for the expected labels before publishing.

5. Back in the report add page path with **+**. Investigate `(not set)` by checking missing parameters, unmatched paths and late tag execution.
