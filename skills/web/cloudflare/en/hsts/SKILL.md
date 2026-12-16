---
name: cloudflare-hsts
title: "HSTS lifetime, subdomains and preload"
description: "Stage browser-enforced HTTPS without locking out subdomains during rollback."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["HSTS", "Preload", "max-age"]
sources:
  - title: "Cloudflare Docs · HTTP Strict Transport Security (HSTS)"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/http-strict-transport-security/"
---

# HSTS lifetime, subdomains and preload

**Zone → SSL/TLS → Edge Certificates → HTTP Strict Transport Security (HSTS)**

Stage browser-enforced HTTPS without locking out subdomains during rollback.

- After checking HTTPS and renewal, choose **Enable HSTS → I understand → Next**. Start with the shortest practical nonzero **Max Age Header**.

- A browser remembers `Strict-Transport-Security` from valid HTTPS. It upgrades later visits locally and refuses certificate errors. Each valid header refreshes the timer.

- **Include subdomains** covers descendants, including DNS-only and delegated hosts. Check those sites independently. **No-Sniff** controls MIME sniffing separately.

![HTTPS + max-age → Browser stores → Local upgrade / max-age=0 → Returning clients → Clear dynamic HSTS](./assets/diagram.svg)

- **Preload** adds a directive. Browser list submission is separate and normally requires at least one year, HTTPS redirects and subdomain coverage. Removal takes browser releases.

- To withdraw dynamic HSTS, save **0 (Disable)** and continue serving valid HTTPS through the previous lifetime. Offline clients retain cached policy. Remove preload separately.
