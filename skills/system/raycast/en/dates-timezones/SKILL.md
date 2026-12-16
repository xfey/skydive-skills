---
name: raycast-dates-timezones
title: "Calculate date intervals and time zones"
description: "Count weekdays, add a duration to a date and convert a meeting time between cities."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Calculator", "Time Zones", "Dates", "Workdays"]
sources:
  - title: "Calculator · Raycast Manual"
    url: "https://manual.raycast.com/calculator"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# Calculate date intervals and time zones

Count weekdays, add a duration to a date and convert a meeting time between cities.

1. Type `days until Dec 31` in **Root Search** for a countdown. `monday in 3 weeks` returns a calendar date.

2. Compare `days left in this month` with `workdays left in this month`. Workdays count Monday through Friday, including weekday holidays.

3. In **Calculator**, `August 5 + 5` adds days and `3:45pm + 5` adds hours. Use `8am to 4pm` for elapsed time.

![days until Dec 31 → Count calendar days · 8am to 4pm → 8 hours elapsed · 3pm EST in Tokyo → Check the next day](./assets/diagram.svg)

4. Enter `3pm EST in Tokyo` to convert an Eastern Standard Time reading. Check the day label when the conversion crosses midnight.

5. For local civil time, use a city such as `3pm New York in Tokyo` so daylight saving can change the offset. `time in Tokyo` shows the current clock.

6. Use `⌘↩` to paste the answer into the previous app, or `⌥⇧⌘C` to keep the original expression with the answer.
