---
name: cloudflare-cron-triggers
title: "Cron Triggers and scheduled events"
description: "Schedule a deployed handler in UTC and inspect its execution history."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers", "Cron Triggers", "UTC"]
sources:
  - title: "Cloudflare Docs · Cron Triggers"
    url: "https://developers.cloudflare.com/workers/configuration/cron-triggers/"
  - title: "Cloudflare Docs · Real-time logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/real-time-logs/"
---

# Cron Triggers and scheduled events

**Workers & Pages → Worker → Settings → Triggers → Cron Triggers**

Schedule a deployed handler in UTC and inspect its execution history.

- Choose **Add** for a Worker with a scheduled handler. Cron dispatches a scheduled event directly. A public HTTP route alone cannot receive that event.

- Use the schedule controls or a five-field expression. Fields from left to right are minute, hour, day of month, month and day of week.

- `*/15 * * * *` runs at minutes 00, 15, 30 and 45. `0 1 * * MON-FRI` runs on weekdays at 01:00 UTC, 09:00 in Beijing and Singapore.

![UTC · 01:00 → +08:00 → 09:00 local / */15 → 00 · 15 · 30 · 45 → 4 runs / hour](./assets/diagram.svg)

- Save the trigger. Changes may take up to 15 minutes to propagate. Review existing expressions for overlapping schedules and account for daylight saving in local targets.

- Open **Settings → Trigger Events → View events** and compare scheduled time, expression and outcome. Use **Logs → Live** during the next run for handler errors.
