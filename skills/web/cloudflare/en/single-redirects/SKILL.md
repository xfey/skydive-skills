---
name: cloudflare-single-redirects
title: "Canonical www and apex redirects"
description: "Move a hostname while retaining paths, query strings and the intended HTTP method."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Single Redirects", "301", "308"]
sources:
  - title: "Cloudflare Docs · Create a redirect rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/url-forwarding/single-redirects/create-dashboard/"
  - title: "Cloudflare Docs · Single Redirects settings"
    url: "https://developers.cloudflare.com/rules/url-forwarding/single-redirects/settings/"
---

# Canonical www and apex redirects

**Zone → Rules → Overview → Create rule → Redirect Rule**

Move a hostname while retaining paths, query strings and the intended HTTP method.

- Ensure the source DNS record is proxied and HTTPS has edge coverage. Choose **Wildcard pattern** and enter `http*://www.example.com/*` or use separate precise scheme patterns.

- For that two-star pattern use `https://example.com/${2}`. The first capture is the optional `s`. With only `https://www.example.com/*` the path is `${1}`.

- Alternatively choose **Custom filter expression** `http.host eq "www.example.com"` and **Dynamic** target `concat("https://example.com", http.request.uri.path)`.

![www · /a?ref=1 → Preserve query → Apex · /a?ref=1 / POST · /submit → 308 → POST · /submit](./assets/diagram.svg)

- For the dynamic target enable **Preserve query string** to carry `?ref=1`. A final wildcard capture already includes the query. Use 302 for temporary or 301 for permanent moves. Choose 307 or 308 respectively when POST method and body must survive.

- For apex to www swap the filter host and destination. Deploy one direction only. A reverse rule at the origin or edge creates a loop.
