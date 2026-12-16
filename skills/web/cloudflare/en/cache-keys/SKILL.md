---
name: cloudflare-cache-keys
title: "Custom cache keys and variant isolation"
description: "Share identical responses without collapsing meaningful language or version variants."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Cache Key", "Query string", "Cookies"]
sources:
  - title: "Cloudflare Docs · Available settings"
    url: "https://developers.cloudflare.com/cache/how-to/cache-rules/settings/"
  - title: "Cloudflare Docs · Cache keys"
    url: "https://developers.cloudflare.com/cache/how-to/cache-keys/"
---

# Custom cache keys and variant isolation

**Zone → Caching → Cache Rules → Create rule → Eligible for cache → Cache Key**

Share identical responses without collapsing meaningful language or version variants.

- Select a public path. A cache key groups requests into stored objects. Compare two complete URLs and decide which differences actually change the response.

- Choose **Add setting → Cache Key**. Available controls vary by plan. Advanced query, header, cookie and user fields generally require Enterprise.

- Exclude tracking parameters such as `utm_source` only when the origin ignores them. Keep selectors like `lang` and asset version `v` in the key.

![?lang=en&utm=x → Exclude utm → Key · lang=en / ?lang=zh&utm=x → Exclude utm → Key · lang=zh](./assets/diagram.svg)

- Query string sorting unifies alternate orders. Avoid sorting when duplicate keys are order-sensitive. Including full cookies or high-cardinality headers can fragment the cache.

- Bypass authenticated responses. For a public language split, request each variant twice and compare body language and `Age`. Purge old variants with a matching scope after key changes.
