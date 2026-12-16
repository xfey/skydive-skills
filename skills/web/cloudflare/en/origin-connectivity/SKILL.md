---
name: cloudflare-origin-connectivity
title: "521 refusal, 522 timeout and 523 unreachable origin"
description: "Find where the connection failed before changing DNS or SSL settings."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Error 521", "Error 522", "Error 523"]
sources:
  - title: "Cloudflare Docs · Error 521"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-521/"
  - title: "Cloudflare Docs · Error 522"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/"
  - title: "Cloudflare Docs · Error 523"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-523/"
---

# 521 refusal, 522 timeout and 523 unreachable origin

**Zone → Analytics → Origin → Filter by hostname**

Find where the connection failed before changing DNS or SSL settings.

- Capture the exact URL, UTC time and Ray ID. Compare **DNS → Records** with the hosting panel and **Rules → Overview → Origin Rules** for destination overrides.

- **521 Web server is down** indicates refusal. Verify the listener is running on the selected origin port, commonly 80 for Flexible or 443 for HTTPS with Full modes.

- **522 Connection timed out** points to a missing timely connection response or stalled initial data. Check load, dropped packets, connection limits and whether current Cloudflare ranges are allowed.

![521 → Connection refused · 522 → Connection timed out · 523 → Unreachable route](./assets/diagram.svg)

- **523 Origin is unreachable** points to a routing failure. Verify the configured IP and upstream network route. Compare every address when only some requests fail.

- Correlate the time with hosting firewall and network logs. A failed connection may never enter an HTTP access log. A connected origin slow to return HTTP suggests 524.
