---
name: gws-recurrence
title: "Recurring events and edit scope"
description: "Set a recurrence rule and apply an edit to one occurrence, the remaining series or every date."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Calendar", "Recurring events", "Edit scope"]
sources:
  - title: "Create a recurring event"
    url: "https://support.google.com/calendar/answer/37115?hl=en"
---

# Recurring events and edit scope

**Calendar → Create → Event → Does not repeat → Custom**

- Set the first date and time. Choose a preset or set the repeat interval, unit and weekdays. For alternate weeks use every 2 weeks.

- Choose an end date or a number of occurrences. A series is limited to 730 occurrences. Save the event.

- Open the occurrence where a change should start, choose **Edit**, change the details and click **Save** to see the scope prompt.

![Edit #2 / #1 / #2 / #3 · This event / — / ✓ / — · Following / — / ✓ / ✓ · All / ✓ / ✓ / ✓](./assets/diagram.svg)

- **This event** changes only the selected date. Use it to move one meeting while keeping the surrounding recurrence pattern.

- **This and following events** applies from that occurrence onward and leaves earlier dates intact. It appears from the second occurrence onward.

- **All events** also changes past occurrences in the series. Confirm the scope before sending any guest updates.
