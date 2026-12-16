---
name: gws-time-zones
title: "Secondary time zones and world clock"
description: "Compare parallel time scales and assign an event’s own start and end zones."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Calendar", "Secondary time zone", "World clock"]
sources:
  - title: "Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
---

# Secondary time zones and world clock

**Calendar → Settings → Settings → General → Time zone**

- Choose **Primary time zone** by city or country. This sets the main time scale used to display events.

- Check **Show additional time zones** and set **Secondary time zone**. If offered, choose a **Tertiary time zone** as well. Compare the columns at the left of the grid.

- For current local times use **Settings → World clock → Show world clock → Add time zone**. Add cities to the sidebar clock without changing the grid.

![London 09:00 → Singapore · GMT · UTC+0 → 17:00 · BST · UTC+1 → 16:00](./assets/diagram.svg)

- For a specific meeting use **Create → Event → More options → Time zone** beside its time. Pick the city where the stated wall-clock time applies.

- Select **Use separate start and end time zones** if the endpoints are in different regions, then **OK → Save**. Guests see the event in their local zones.

- For recurring events select a region instead of assuming a fixed UTC offset. London 09:00 corresponds to Singapore 17:00 in winter and 16:00 during British Summer Time.
