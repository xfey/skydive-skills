---
name: cloudflare-address-records
title: "A, AAAA and CNAME targets and TTL"
description: "Map names to addresses or aliases and plan around resolver caches."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["A", "AAAA", "CNAME", "TTL"]
sources:
  - title: "Cloudflare Docs · DNS record types"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/"
  - title: "Cloudflare Docs · Time to Live (TTL)"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/"
---

# A, AAAA and CNAME targets and TTL

**Zone → DNS → Records → Add record**

Map names to addresses or aliases and plan around resolver caches.

- Choose **Type** first. Enter `@` for the zone apex or `www` for a relative name. Review the expanded name before **Save**.

- **A** accepts IPv4 such as `192.0.2.10`. **AAAA** takes IPv6 such as `2001:db8::10`. Update both families when moving a dual-stack site.

- **CNAME** takes a hostname such as `origin.example.net`. Omit scheme, path and port. Remove conflicting A/AAAA or CNAME entries at that owner.

![A → 192.0.2.10 · AAAA → 2001:db8::10 · CNAME → origin.example.net](./assets/diagram.svg)

- Proxied records lock **TTL** to **Auto** (300 seconds). DNS only allows Auto or 60 seconds to one day, starting at 30 seconds on Enterprise.

- Lower a DNS-only TTL at least one old TTL before cutover. Cached answers retain the original timer. HTTP cache purges have no effect on it.
