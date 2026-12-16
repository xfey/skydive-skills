---
name: cloudflare-http-traffic
title: "Traffic analytics and origin comparisons"
description: "Compare requests, bandwidth, cache behavior and response codes across a shared interval."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Analytics", "HTTP Traffic", "Status codes"]
sources:
  - title: "Cloudflare Docs · Zone Analytics"
    url: "https://developers.cloudflare.com/analytics/account-and-zone-analytics/zone-analytics/"
  - title: "Cloudflare Docs · Status codes"
    url: "https://developers.cloudflare.com/analytics/account-and-zone-analytics/status-codes/"
---

# Traffic analytics and origin comparisons

**Zone → Analytics → Traffic (HTTP Traffic)**

Compare requests, bandwidth, cache behavior and response codes across a shared interval.

- Select a time range spanning the change and compare a baseline of similar duration. New Analytics shares filters across tabs. Older navigation uses **Analytics & Logs → HTTP Traffic**.

- **Requests** counts HTTP transactions including bots and assets. **Bandwidth** measures transferred data. Unique visitors are estimates. One page load can request many objects.

- Add hostname, path and response status filters where available. Separate `www` from the apex, then compare the same slice in **Cache** and **Origin**.

![Cache HIT → Edge 200 → No origin request / Cache MISS → Origin 200 → Edge 200](./assets/diagram.svg)

- An edge status describes the visitor response. An origin status requires an upstream response. A cache hit or edge block can have no corresponding origin status.

- For a 403 spike open **Security → Analytics → Events** with the same time and hostname. Check sampling and plan limits before comparing raw counts across views.
