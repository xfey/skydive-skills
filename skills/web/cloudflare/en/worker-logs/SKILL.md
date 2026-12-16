---
name: cloudflare-worker-logs
title: "Live log tail and stored Worker invocations"
description: "Follow new invocations and distinguish streamed events from retained logs."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers Logs", "Live", "Tail"]
sources:
  - title: "Cloudflare Docs · Real-time logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/real-time-logs/"
  - title: "Cloudflare Docs · Workers Logs"
    url: "https://developers.cloudflare.com/workers/observability/logs/workers-logs/"
---

# Live log tail and stored Worker invocations

**Workers & Pages → Worker → Logs → Live**

Follow new invocations and distinguish streamed events from retained logs.

- Open **Live** before reproducing a request. The real-time tail receives new invocations while connected. Select the Worker actually bound to the affected route.

- Trigger one request or wait for a scheduled event. Match timestamp, URL or trigger and inspect the invocation outcome, exceptions and application logs.

- A returned HTTP 500 can be an ordinary application response. Distinguish the response status from an exception or CPU limit outcome before changing the route.

![New request → Live tail → Open session / Past request → Workers Logs → Retention window](./assets/diagram.svg)

- For earlier requests open **Observability** and check **Workers Logs** collection, sampling and time range. Enabling retention cannot reconstruct past uncollected events.

- High traffic can cause live sampling. If an event is missing, check the selected environment, route precedence and any edge block that occurred before invocation.
