---
name: cloudflare-purge-cache
title: "Targeted cache purge and Purge Everything"
description: "Invalidate the smallest set of stale edge objects, including URL variants."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Purge Cache", "Cache-Tag", "Prefix"]
sources:
  - title: "Cloudflare Docs · Purge cache"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/"
  - title: "Cloudflare Docs · Purge cache key resources"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/purge-cache-key/"
---

# Targeted cache purge and Purge Everything

**Zone → Caching → Configuration → Purge Cache → Custom Purge**

Invalidate the smallest set of stale edge objects, including URL variants.

- Choose **URL** for individual files. Paste full URLs with scheme, hostname, case-sensitive path and any query that participates in the cache key.

- For **Prefix** enter `example.com/assets/` without a scheme or wildcard. Keep the trailing slash to avoid matching sibling names like `assets-old`.

- **Hostname** clears one host. **Tag** matches values previously attached by the origin in `Cache-Tag`. A DNS record tag has no effect on cached responses.

![URL → /assets/a.css → One object / Prefix → example.com/assets/ → Directory tree](./assets/diagram.svg)

- For keys varying by request headers, URL alone can miss variants. Use a matching tag, prefix or hostname. **Purge Everything** invalidates the zone and can create a surge at the origin.

- Confirm the purge, then inspect a fresh GET and `CF-Cache-Status`. Browser and service worker caches may still serve older copies.
