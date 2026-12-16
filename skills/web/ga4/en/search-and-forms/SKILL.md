---
name: ga4-search-and-forms
title: "Site search parameters and form interactions"
description: "Capture custom query keys and distinguish form starts, submits and accepted leads."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Enhanced measurement", "Settings", "view_search_results", "form_submit"]
sources:
  - title: "Enhanced measurement events"
    url: "https://support.google.com/analytics/answer/9216061?hl=en"
  - title: "Create event-scoped custom dimensions"
    url: "https://support.google.com/analytics/answer/14239696?hl=en"
---

# Site search parameters and form interactions

**Admin → Data collection and modification → Data streams → Web → Select stream → Enhanced measurement → Settings ⚙**

1. Expand **Site search → Show advanced settings**. Compare the results URL with the default keys `q,s,search,query,keyword`.

2. For `?term=boots` append `term` to the comma-separated search term query parameters. Leave out `?`, the equal sign and the value. Save the settings.

3. An additional query key such as `category` produces `q_category`. Inspect `view_search_results → search_term` in **DebugView**. A search without a query string needs separate instrumentation.

![?term=boots → Search key    term → search_term = boots · First interaction → form_start → form_id · Submit action → form_submit → form_destination](./assets/search-and-forms.svg)

4. Turn on **Form interactions**. Compare the first interaction in a session (`form_start`) with `form_submit`. A submit can still fail server validation.

5. For a report by form, register `form_id` under **Admin → Data display → Custom definitions → Create custom dimension** with **Event** scope. Use a confirmed success signal for accepted leads.
