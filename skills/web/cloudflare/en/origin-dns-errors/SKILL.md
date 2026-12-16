---
name: cloudflare-origin-dns-errors
title: "1000 prohibited IP and 1016 origin DNS errors"
description: "Distinguish a forbidden origin endpoint from an unresolvable upstream hostname."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Error 1000", "Error 1016", "Origin DNS"]
sources:
  - title: "Cloudflare Docs · Error 1000"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1000/"
  - title: "Cloudflare Docs · Error 1016"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1016/"
---

# 1000 prohibited IP and 1016 origin DNS errors

**Zone → DNS → Records → Search hostname → Edit**

Distinguish a forbidden origin endpoint from an unresolvable upstream hostname.

- Record the numeric code in the Cloudflare error page, hostname, Ray ID and time. Public lookups of proxied records return edge IPs, so inspect **Content** in the dashboard.

- **1000 — DNS points to prohibited IP** often means an A record contains a Cloudflare edge IP copied from public DNS. Compare A/AAAA values with the hosting provider’s actual origin addresses.

- Inspect load balancer targets and reverse proxy settings for traffic sent back to the same proxied hostname. Correct the endpoint or loop while retaining intended proxy protection.

![1000 → Prohibited IP → Check origin address / 1016 → Unresolved name → Follow CNAME](./assets/diagram.svg)

- **1016 — Origin DNS Error** means Cloudflare cannot resolve the upstream name. Follow each CNAME to a working address. Look for a deleted provider target, typo or missing terminal A/AAAA.

- If DNS looks correct check **Origin Rules** DNS overrides, load balancer fallback pools and SaaS fallback origins. Retest the exact hostname after correcting the active target.
