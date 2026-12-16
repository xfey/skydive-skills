---
name: cloudflare-cache-rules
title: "Cache eligibility and TTL overrides"
description: "Set public cache eligibility and exclude personalized responses before tuning lifetimes."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Cache Rules", "Edge TTL", "Bypass"]
sources:
  - title: "Cloudflare Docs · Create a rule in the dashboard"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/create-dashboard/"
  - title: "Cloudflare Docs · Available settings"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/settings/"
---

# Cache eligibility and TTL overrides

**Zone → Caching → Cache Rules → Create rule**

Set public cache eligibility and exclude personalized responses before tuning lifetimes.

- Use a custom filter such as `http.host eq "example.com" and starts_with(http.request.uri.path, "/static/")`. **Eligible for cache** lets normally dynamic types such as HTML enter consideration.

- Choose **Bypass cache** for login, account, cart and session-dependent requests. Place specific exclusions after overlapping broad eligibility rules so the exclusion wins.

- Under **Edge TTL** respect origin Cache-Control, choose fallback behavior when absent, or override for a fixed duration. Overriding private content risks serving one user’s data to another.

![/static/a.css → Eligible → MISS → HIT / /account/ → Bypass → Origin response](./assets/diagram.svg)

- Use **Status Code TTL** for shorter error caching where available. **Browser TTL** controls downstream freshness independently. Purging the edge leaves local browser copies intact.

- Deploy and compare repeat GET responses in the browser Network panel. `CF-Cache-Status: MISS` then `HIT` shows reuse. Eligibility alone cannot guarantee a hit.
