---
name: raycast-my-schedule
title: "Join meetings from My Schedule and the menu bar"
description: "Choose calendars, surface upcoming calls and distinguish opening an event from joining it."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["My Schedule", "Calendar", "Conference Link", "Menu Bar"]
sources:
  - title: "Calendar · Raycast Manual"
    url: "https://manual.raycast.com/calendar"
---

# Join meetings from My Schedule and the menu bar

Choose calendars, surface upcoming calls and distinguish opening an event from joining it.

1. Sync the account in macOS **Calendar**. Grant Raycast access under **System Settings → Privacy & Security → Calendars**.

2. In **Settings → Calendar → Enabled Calendars**, select the calendars to include. **Default Application** decides which app opens event details.

3. Run **My Schedule**. On an event `↩` opens the details and `⌘↩` joins its conference link. Use `⌘K` for invitations and availability.

![Event + ↩ → Open calendar details · Event + ⌘↩ → Join the conference · Menu bar → Show calls 5 minutes early](./assets/diagram.svg)

4. Set **Show Events in Menu Bar** from **Never** to a lead time such as 5 minutes. Enable **Only show events with a conference link** to keep calls in view.

5. Click the menu bar event and choose the join action. For the next call shown at the top of **Root Search**, `↩` joins directly.

6. **Display Options** controls the Root Search time window. **Auto Join Meetings** is separate and can prompt with **Confirm before joining**.
