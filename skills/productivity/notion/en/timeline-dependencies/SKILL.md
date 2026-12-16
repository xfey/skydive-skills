---
name: notion-timeline-dependencies
title: "Timeline dependencies and automatic date shifts"
description: "A dependency orders two pages in time. The shift policy determines whether moving the predecessor also moves the successor."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Timeline", "Dependencies", "Date shifting", "Avoid weekends"]
sources:
  - title: "Sub-items & dependencies"
    url: "https://www.notion.com/help/tasks-and-dependencies"
  - title: "Timeline view"
    url: "https://www.notion.com/help/timelines"
  - title: "Break tasks into manageable steps with sub-tasks and dependencies"
    url: "https://www.notion.com/help/guides/tasks-manageable-steps-sub-tasks-dependencies"
---

# Timeline dependencies and automatic date shifts

A dependency orders two pages in time. The shift policy determines whether moving the predecessor also moves the successor.

1. Open `Database settings → More settings → Dependencies`, choose a shift rule and select `Turn on dependencies`.

2. On the timeline hover over A and drag its right-hand arrow to B. A lists B under Blocking and B lists A under Blocked by. Reversing the link reverses the constraint.

3. `Shift only when dates overlap` lets the gap shrink until the two intervals conflict.

![A blocks B — A moves +2 days · Blocked by A — B moves +2 days · Gap unchanged — Maintain interval](./assets/diagram.svg)

4. `Shift & maintain time between items` carries the date change forward. Delaying A by two days moves B by two days before weekend adjustments.

5. `Do not automatically shift` keeps the link while leaving dates manual. With automatic shifts, `Avoid weekends` keeps shifted endpoints off weekends.
