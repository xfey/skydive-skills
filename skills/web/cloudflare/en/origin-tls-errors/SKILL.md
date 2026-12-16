---
name: cloudflare-origin-tls-errors
title: "525 handshake and 526 certificate failures"
description: "Isolate origin TLS negotiation from strict validation of the presented certificate."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Error 525", "Error 526", "SNI"]
sources:
  - title: "Cloudflare Docs · Error 525"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/"
  - title: "Cloudflare Docs · Error 526"
    url: "https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/"
---

# 525 handshake and 526 certificate failures

**Zone → SSL/TLS → Overview → Encryption mode**

Isolate origin TLS negotiation from strict validation of the presented certificate.

- A Cloudflare error page delivered over HTTPS means the browser reached the edge. Inspect the origin hop even when **Edge Certificates** shows Active.

- **525 SSL handshake failed** can occur with Full or Full (strict). Verify TLS is listening on the selected port and a certificate is installed on the correct virtual host.

- Review SNI support, compatible ciphers, origin TLS logs and any Authenticated Origin Pulls requirement. Check **Origin Rules** for port or Host overrides.

![525 → TLS negotiation → Port · SNI · ciphers / 526 → Certificate checks → SAN · dates · chain](./assets/diagram.svg)

- **526 Invalid SSL certificate** means strict validation failed. Compare the requested name with SANs, check validity dates and revocation, and inspect missing intermediate certificates.

- Install a complete trusted chain or matching **SSL/TLS → Origin Server → Origin CA** pair. Keep strict verification once repaired. Full without validation can mask the defect.
