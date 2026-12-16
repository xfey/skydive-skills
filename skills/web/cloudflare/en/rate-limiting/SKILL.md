---
name: cloudflare-rate-limiting
title: "Rate counters, periods and mitigation timeout"
description: "Separate requests that increment a counter from those subject to the action."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rate limiting", "Counting expression", "Period"]
sources:
  - title: "Cloudflare Docs · Create a rate limiting rule in the dashboard"
    url: "https://developers.cloudflare.com/waf/rate-limiting-rules/create-zone-dashboard/"
  - title: "Cloudflare Docs · Rate limiting parameters"
    url: "https://developers.cloudflare.com/waf/rate-limiting-rules/parameters/"
---

# Rate counters, periods and mitigation timeout

**Zone → Security → Security rules → Create rule → Rate limiting rules**

Separate requests that increment a counter from those subject to the action.

- Define the mitigation scope, e.g. `http.request.method eq "POST" and http.request.uri.path eq "/login"`. Check **Also apply rate limiting to cached assets** if cached traffic should count.

- Under **With the same characteristics** choose IP or another available key. Each combination has its own counter. Users behind one NAT may share an IP counter.

- By default the matching filter drives counting. If available, enable **Use custom counting expression** for failures only. Repeat the endpoint conditions and add `http.response.code eq 401`.

![POST /login → 401 · count +1 → 20 / 10 s / Same client → Threshold exceeded → Timed block](./assets/diagram.svg)

- Set **When rate exceeds** to a request count and period, e.g. 20 in 10 seconds where available. Counters are distributed and enforcement can lag, so this is approximate.

- Select **Block** or a supported challenge. **Duration** (mitigation timeout) governs the action duration independently of the counting window. Inspect 429 responses and Security Events.
