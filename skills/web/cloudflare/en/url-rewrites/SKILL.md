---
name: cloudflare-url-rewrites
title: "URL path rewrites and query replacement"
description: "Translate an incoming URL internally while keeping the browser address stable."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Transform Rules", "URL Rewrite", "Path"]
sources:
  - title: "Cloudflare Docs · Create a URL rewrite rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/url-rewrite/create-dashboard/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# URL path rewrites and query replacement

**Zone → Rules → Overview → Create rule → URL Rewrite Rule**

Translate an incoming URL internally while keeping the browser address stable.

- For **Wildcard pattern**, set **Path → Target path** to `/old/*` and **Rewrite to** to `/new/${1}`. Capture numbers follow wildcard order.

- A custom filter can combine hostname with `starts_with(http.request.uri.path, "/old/")`. Use **Static** for one destination or **Dynamic** for an expression.

- Configure **Query** separately. Preserve it to pass parameters through, or rewrite to a value such as `view=compact` without the leading question mark.

![/old/a?p=1 → Keep query → /new/a?p=1 / /old/a?p=1 → Replace query → /new/a?view=compact](./assets/diagram.svg)

- A rewrite changes the internal URI without emitting a 3xx. Change origin hostname or port in **Origin Rules**. Use a Redirect Rule for a visible URL change.

- Later WAF and cache filters can see `/new/`. Same-phase rewrites evaluate the phase input, so a second rule matching only the first result will miss.
