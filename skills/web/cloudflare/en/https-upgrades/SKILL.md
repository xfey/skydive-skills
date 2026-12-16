---
name: cloudflare-https-upgrades
title: "HTTPS redirects and mixed content rewrites"
description: "Distinguish a visitor redirect from resource URL rewriting and opportunistic transport."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["HTTPS", "Redirect", "Mixed content"]
sources:
  - title: "Cloudflare Docs · Automatic HTTPS Rewrites"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/automatic-https-rewrites/"
  - title: "Cloudflare Docs · Opportunistic Encryption"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/opportunistic-encryption/"
---

# HTTPS redirects and mixed content rewrites

**Zone → SSL/TLS → Edge Certificates**

Distinguish a visitor redirect from resource URL rewriting and opportunistic transport.

- Check the HTTPS version of each proxied host first. **Always Use HTTPS** returns a permanent redirect for HTTP requests across the zone.

- For exceptions use a scoped **Rules → Overview → Redirect Rule** instead of the global switch. Avoid competing origin redirects back to HTTP.

- **Automatic HTTPS Rewrites** changes eligible HTTP resource links in the response when HTTPS is known to work. The page URL can stay unchanged.

![HTTP page → Always Use HTTPS → 301 → HTTPS / HTTP image → Eligible rewrite → HTTPS image](./assets/diagram.svg)

- Use the browser Console to locate remaining mixed content, especially dynamically assembled URLs. Fix links at the source or move resources to an HTTPS host.

- **Opportunistic Encryption** advertises an encrypted alternative to compatible browsers while preserving the HTTP scheme. It provides no HTTPS identity indicator or HSTS policy.
