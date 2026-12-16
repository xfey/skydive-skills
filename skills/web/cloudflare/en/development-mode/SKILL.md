---
name: cloudflare-development-mode
title: "Development Mode and stale asset isolation"
description: "Separate temporary edge bypass from invalidation and browser caching."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Development Mode", "Cache bypass", "Polish"]
sources:
  - title: "Cloudflare Docs · Development Mode"
    url: "https://developers.cloudflare.com/cache/reference/development-mode/"
  - title: "Cloudflare Docs · Purge cache"
    url: "https://developers.cloudflare.com/cache/how-to/purge-cache/"
---

# Development Mode and stale asset isolation

**Zone → Caching → Configuration → Development Mode**

Separate temporary edge bypass from invalidation and browser caching.

- Turn on **Development Mode** for a zone-wide comparison. Cloudflare temporarily bypasses edge caching and Polish while keeping the web proxy in place.

- The setting expires after three hours or when switched off manually. Cached files remain stored. Expect additional requests to reach the origin.

- Open browser developer tools → **Network → Disable cache** with tools open. Reload the exact URL, check for a service worker response and compare the response body.

![Mode on → Bypass · 3 h → Origin copy / Mode expires → Cache resumes → Old entry possible](./assets/diagram.svg)

- If old content persists, check origin deployment, application cache and upstream CDN layers. If bypass fixes it, purge affected URLs before normal caching resumes.

- For a persistent exception limited to one path, create a **Cache Rule → Bypass cache**. Check subsequent GETs after turning Development Mode off.
