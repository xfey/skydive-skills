---
name: ga4-audience-triggers
title: "Audience entry and refresh triggers"
description: "Generate an event when a user qualifies and control repeat triggers for existing members."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Segments & Audiences", "Audience trigger", "+ Create new"]
sources:
  - title: "Audience triggers"
    url: "https://support.google.com/analytics/answer/9934109?hl=en"
  - title: "Create, edit, and archive audiences"
    url: "https://support.google.com/analytics/answer/9267572?hl=en"
---

# Audience entry and refresh triggers

**Admin → Data display → Audiences → New audience → Create a custom audience → Audience trigger → + Create new**

1. Define the audience criteria first. The trigger is on the right of the condition builder. It runs when Analytics evaluates membership.

2. Enter a distinct event name such as `qualified_buyer`. Avoid reusing the underlying `purchase` name, which would combine different signals.

3. Leave the extra event option clear for entry only. Enable **Create an additional event (up to one per day) when audience membership refreshes** to fire again for qualifying members, at most once per day.

![Eligibility → Conditions met → User joins · Entry → New member → Event fires · Refresh option → Existing member → At most daily](./assets/audience-triggers.svg)

4. Click **Save** for the trigger and save the audience. Look for the resulting event under **Reports → Engagement → Events** after processing.

5. A property supports up to 20 audience trigger events. Trigger events cannot serve as audience conditions. Mark the result as a key event separately if needed.
