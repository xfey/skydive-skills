---
name: ga4-enhanced-measurement
title: "Enhanced measurement switches and automatic events"
description: "Map web interactions to collected events and spot duplicate page views."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Enhanced measurement", "Settings"]
sources:
  - title: "Enhanced measurement events"
    url: "https://support.google.com/analytics/answer/9216061?hl=en"
---

# Enhanced measurement switches and automatic events

**Admin → Data collection and modification → Data streams → Web → Select stream → Enhanced measurement → Settings ⚙**

1. An Editor can turn on the main switch, open the gear, adjust individual options and **Save**. Check automatic event detection in the Google tag if a switch has no effect.

2. **Page views** tracks loads. Under advanced settings review browser history changes before also sending manual `page_view` events on a single-page site.

3. **Scrolls** fires once per page at 90% vertical depth. **Outbound clicks** sends `click` with `link_domain` and `link_url`, excluding configured cross-domain destinations.

![Scrolls → 90% visible → scroll · Outbound clicks → External domain → click · File downloads → PDF link → file_download](./assets/enhanced-measurement.svg)

4. **Video engagement** requires embedded YouTube with JS API support. Look for `video_start`, `video_progress` at 10/25/50/75% and `video_complete`.

5. **File downloads** measures a click on a recognized extension such as PDF. Open `file_download` in **Admin → Data display → DebugView** to inspect `file_name`. Completion of the transfer is unknown.

6. **Site search** detects result URLs. **Form interactions** tracks starts and submissions. Disable overlapping Tag Manager triggers before counting these events together.
