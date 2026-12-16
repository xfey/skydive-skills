---
name: cloudflare-edge-certificates
title: "Universal SSL coverage and TLS versions"
description: "Match a proxied hostname to an active certificate and negotiate compatible TLS versions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Universal SSL", "TLS", "Edge certificates"]
sources:
  - title: "Cloudflare Docs · Universal SSL"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/"
  - title: "Cloudflare Docs · Minimum TLS Version"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/minimum-tls/"
---

# Universal SSL coverage and TLS versions

**Zone → SSL/TLS → Edge Certificates**

Match a proxied hostname to an active certificate and negotiate compatible TLS versions.

- Expand the certificate pack. Compare **Hosts**, issuer, expiry and status. Wait for **Active** on the exact requested name before enforcing HTTPS.

- On full DNS setup Universal SSL normally covers `example.com` and `*.example.com`. The wildcard covers `shop.example.com` but misses `a.shop.example.com`.

- For deeper names order suitable advanced coverage or use Total TLS where available. For pending validation, inspect DCV instructions and restrictive CAA records.

![shop.example.com → *.example.com → Covered / a.shop.example.com → *.example.com → Outside wildcard](./assets/diagram.svg)

- **Minimum TLS Version** sets the visitor floor. Raising it to 1.2 excludes clients offering only 1.0/1.1. **TLS 1.3** enables negotiation with newer clients.

- A DNS-only host presents its own server certificate. Inspect the browser’s certificate subject and SANs before changing edge settings for that host.
