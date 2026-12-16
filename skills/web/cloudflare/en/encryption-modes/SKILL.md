---
name: cloudflare-encryption-modes
title: "Encryption modes across both TLS hops"
description: "Choose the origin protocol and certificate checks for proxied traffic."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["SSL/TLS", "Flexible", "Full (strict)"]
sources:
  - title: "Cloudflare Docs · Encryption modes"
    url: "https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/"
  - title: "Cloudflare Docs · ERR_TOO_MANY_REDIRECTS"
    url: "https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/"
---

# Encryption modes across both TLS hops

**Zone → SSL/TLS → Overview → Configure**

Choose the origin protocol and certificate checks for proxied traffic.

- **Automatic SSL/TLS** tests upgrades across eligible hosts. Choose **Custom SSL/TLS** to pin an encryption mode and **Save**.

- **Off** uses HTTP and leaves visitors without HTTPS protection. **Flexible** terminates HTTPS at Cloudflare and sends HTTP to the origin on the usual HTTPS path.

- If that origin redirects every HTTP request to HTTPS, Flexible repeats the redirect. Install a valid origin certificate and switch to **Full (strict)**.

![Flexible · HTTPS → Edge TLS → HTTP origin / Full (strict) · HTTPS → Edge TLS → Verified TLS](./assets/diagram.svg)

- **Full** mirrors the visitor scheme. HTTPS uses encrypted origin transport without validating the certificate. **Full (strict)** also checks dates, trusted issuer and hostname.

- Use a public CA or Cloudflare Origin CA for strict validation. To upgrade HTTP visitors as well, enable **Edge Certificates → Always Use HTTPS** once HTTPS works.
