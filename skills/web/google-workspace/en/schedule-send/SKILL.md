---
name: gws-schedule-send
title: "Schedule send and reschedule a draft"
description: "Queue messages for a specific time and return them to drafts for changes."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Schedule send", "Drafts"]
sources:
  - title: "Schedule emails to send"
    url: "https://support.google.com/mail/answer/9214606?hl=en&co=GENIE.Platform%3DDesktop"
---

# Schedule send and reschedule a draft

**Gmail → Compose → arrow beside Send → Schedule send**

- Choose a suggested slot or **Pick date & time**. Check the calendar date and clock before confirming **Schedule send**.

- Gmail uses the time zone in effect when you schedule. For a recipient in another zone, convert the desired delivery time first.

- Open **Scheduled** in the left sidebar to see queued mail. Up to 100 messages can be scheduled at once.

![Scheduled → Queued · Cancel send → Drafts · Schedule send → New time](./assets/diagram.svg)

- Select the queued message and click **Cancel send**. The message returns to **Drafts** and loses its scheduled time.

- Edit the draft, reopen the arrow menu and schedule again. Clicking the main **Send** button instead sends immediately.

- Delivery can lag by a few minutes. Once dispatched, the message leaves **Scheduled** and the queue’s cancel control is gone.
