---
name: cloudflare-redirect-loops
title: "ERR_TOO_MANY_REDIRECTS and conflicting policies"
description: "Identify repeated scheme or hostname changes in a redirect chain."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["ERR_TOO_MANY_REDIRECTS", "Flexible", "Location"]
sources:
  - title: "Cloudflare Docs · ERR_TOO_MANY_REDIRECTS"
    url: "https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/"
  - title: "Cloudflare Docs · HTTP Strict Transport Security (HSTS)"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/http-strict-transport-security/"
---

# ERR_TOO_MANY_REDIRECTS and conflicting policies

**Zone → SSL/TLS → Overview** · **Zone → Rules → Overview**

Identify repeated scheme or hostname changes in a redirect chain.

- In the browser Network panel enable **Preserve log** and disable cache while open. Reload and compare each 301, 302, 307 or 308 with its `Location` header.

- Repeated identical HTTPS URLs often indicate **Flexible** plus an origin forcing HTTPS. Cloudflare keeps sending HTTP upstream and receiving the same redirect.

- After installing a valid origin certificate choose **Full (strict)**. Ensure the application recognizes the original scheme through trusted proxy headers such as `X-Forwarded-Proto`.

![HTTPS → Flexible → HTTP → 301 → same HTTPS / HTTPS → Strict → HTTPS → 200](./assets/diagram.svg)

- Alternating HTTP and HTTPS suggests an origin downgrade conflicting with **Always Use HTTPS** or browser HSTS. Remove the downgrade. Browser-internal upgrades may have no server response.

- Alternating www and apex points to opposing Single, Bulk, legacy Page Rules or application redirects. Keep one canonical destination and retest in a fresh profile to exclude cached permanent redirects.
