---
name: notion-calendar-timeline
title: "Calendar dates and timeline ranges"
description: "Calendar cards occupy days. Timeline bars encode the start and end of an interval."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Calendar", "Timeline", "Edge handle"]
sources:
  - title: "Calendar view"
    url: "https://www.notion.com/help/calendars"
  - title: "Timeline view"
    url: "https://www.notion.com/help/timelines"
  - title: "Database properties"
    url: "https://www.notion.com/help/database-properties"
---

# Calendar dates and timeline ranges

Calendar cards occupy days. Timeline bars encode the start and end of an interval.

1. Add `+ → Calendar`. Under `Layout → Show calendar by` choose the date property. Set `Show calendar as → Week` to see one week.

2. Drag a card to another day to update that date. Drag its left or right edge to span multiple days.

3. For `+ → Timeline`, enable `End date` in a date cell. Under `Layout → Show timeline by` select that range or map two date properties to start and end.

![Calendar — Drag to reschedule · Timeline — Start → end · Edge handle — Change duration](./assets/diagram.svg)

4. Drag the middle of a bar to preserve duration, an edge to change a boundary. Use the time scale to zoom between short and long intervals.

5. Use `>>` or `<<` to toggle the left table. `Layout → Table properties` controls its columns separately from properties on bars.
