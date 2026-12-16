---
name: cloudflare-cache-defaults
title: "Caching Level and Browser Cache TTL"
description: "Control query-string variants separately from how long visitors reuse a response."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Browser Cache TTL", "Caching Level", "Query string"]
sources:
  - title: "Cloudflare Docs · Caching levels"
    url: "https://developers.cloudflare.com/cache/how-to/set-caching-levels/"
  - title: "Cloudflare Docs · Set Browser Cache TTL"
    url: "https://developers.cloudflare.com/cache/how-to/edge-browser-cache-ttl/set-browser-ttl/"
---

# Caching Level and Browser Cache TTL

**Zone → Caching → Configuration**

Control query-string variants separately from how long visitors reuse a response.

- Under **Caching Level**, **Standard** gives `app.css?v=1` and `app.css?v=2` separate cache entries. Use this for query-based versioning.

- **Ignore Query String** shares one object for eligible static extensions. A changed version query can still return old bytes. **No Query String** only caches URLs without parameters.

- Set **Browser Cache TTL → Respect Existing Headers** to keep origin freshness policy. A fixed zone TTL can raise a shorter origin lifetime to that minimum.

![Standard → ?v=1 ≠ ?v=2 → Two CSS objects / Ignore query → ?v=1 = ?v=2 → Shared CSS](./assets/diagram.svg)

- Use **Cache Rules → Browser TTL** for path-specific behavior. **Edge TTL** independently affects Cloudflare reuse. Inspect `Cache-Control` and `Expires` in Network.

- Use fingerprinted filenames for long browser lifetimes. An edge purge cannot recall a fresh local file, so a new filename is the reliable change signal.
