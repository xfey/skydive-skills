---
name: cloudflare-origin-responses
title: "520 unexpected responses and 524 timeouts"
description: "Separate malformed HTTP from a connected origin that is too slow to respond."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Error 520", "Error 524", "Proxy Read Timeout"]
sources:
  - title: "Cloudflare Docs · Error 520"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-520/"
  - title: "Cloudflare Docs · Error 524"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/"
---

# 520 unexpected responses and 524 timeouts

**Zone → Analytics → Traffic → Filter by response status**

Separate malformed HTTP from a connected origin that is too slow to respond.

- Filter to a single hostname and path where available. Compare the failing method and payload size with a successful request and record the UTC time and Ray ID.

- **520** covers empty, unexpected or malformed origin responses. Check application crashes, abrupt closes, missing HTTP status and oversized headers above 128 KB, including cookies.

- If 520 began with protocol changes, compare **Speed → Settings → Protocol Optimization → HTTP/2 to Origin** with actual upstream support. Inspect origin error logs for protocol violations.

![520 → Connected → Invalid HTTP / 524 → Connected → Read / write timeout](./assets/diagram.svg)

- **524** indicates a successful connection followed by a read or write timeout. Current default Proxy Read Timeout is 125 seconds. A stalled upload can hit the separate 30-second write timeout.

- Compare origin processing time, database latency and queued jobs. For long exports use asynchronous generation with a status page. Eligible Enterprise zones can adjust the read timeout.
