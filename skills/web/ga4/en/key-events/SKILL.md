---
name: ga4-key-events
title: "Key events and counting methods"
description: "Mark an outcome and decide how repeated occurrences contribute within one session."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Events", "Recent events / Key events", "Conversions"]
sources:
  - title: "Tutorial: Set up a key event"
    url: "https://support.google.com/analytics/answer/12966437?hl=en"
  - title: "Change the counting method of key events"
    url: "https://support.google.com/analytics/answer/13366706?hl=en"
---

# Key events and counting methods

**Admin → Data display → Events → Recent events / Key events**

1. In **Recent events** click the star beside the exact event name. For a new event enable **Mark as key event** during creation. Earlier GA4 interfaces called these conversions.

2. In **Key events** open the row’s **⋮ → Change counting method**. The setting belongs to this event across the property.

3. **Once per event** counts every trigger. Three separate purchases within a session contribute three key events. This is the recommended default for new key events.

![One session → 3 submissions → Event count    3 · Once per event → 1 + 1 + 1 → 3 key events · Once per session → First occurrence → 1 key event](./assets/key-events.svg)

4. **Once per session** counts only the first occurrence of that event in each session. Three submissions contribute one key event while **Event count** remains three.

5. **Save**. Counting changes apply going forward. Use the Key events column selector in acquisition reports to isolate this event. Google Ads bidding requires a corresponding Ads conversion.
