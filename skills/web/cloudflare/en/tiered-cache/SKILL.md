---
name: cloudflare-tiered-cache
title: "Tiered Cache and Cache Reserve eligibility"
description: "Consolidate edge misses and retain eligible objects beyond ordinary edge eviction."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Tiered Cache", "Smart Tiered Cache", "Cache Reserve"]
sources:
  - title: "Cloudflare Docs · Tiered Cache"
    url: "https://developers.cloudflare.com/cache/how-to/tiered-cache/"
  - title: "Cloudflare Docs · Cache Reserve"
    url: "https://developers.cloudflare.com/cache/advanced-configuration/cache-reserve/"
---

# Tiered Cache and Cache Reserve eligibility

**Zone → Caching → Tiered Cache or Cache Reserve**

Consolidate edge misses and retain eligible objects beyond ordinary edge eviction.

- Enable **Tiered Cache** and select **Smart Tiered Cache** where offered. Lower tiers ask an upper tier for missing objects before contacting the origin.

- Smart topology chooses an upper tier near the origin. For origins behind anycast, review **Origin Configuration** and available region hints.

- In **Cache Reserve** review billing before activation. Persistent storage can satisfy an upper-tier miss. Storage and operations incur separate charges.

![Edge miss → Upper tier → Reserve miss → Origin fetch → Store eligible → Edge response](./assets/diagram.svg)

- Admission requires cacheable content, a freshness TTL of at least ten hours and `Content-Length`. Image transformations can retain originals while resized variants remain outside Reserve.

- Freshness controls revalidation. Retention starts at 30 days and renews with access. URL purge removes stored content directly, broader invalidations may leave billable storage temporarily.
