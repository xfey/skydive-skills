---
name: cloudflare-origin-rules
title: "Origin DNS, Host, SNI and destination port"
description: "Separate the upstream network endpoint from the virtual host and TLS name."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Origin Rules", "Host", "SNI", "Resolve Override"]
sources:
  - title: "Cloudflare Docs · Origin Rules"
    url: "https://developers.cloudflare.com/rules/origin-rules/"
  - title: "Cloudflare Docs · Origin Rules settings"
    url: "https://developers.cloudflare.com/rules/origin-rules/features/"
---

# Origin DNS, Host, SNI and destination port

**Zone → Rules → Overview → Create rule → Origin Rule**

Separate the upstream network endpoint from the virtual host and TLS name.

- Match a proxied hostname and path, for example `http.host eq "example.com" and starts_with(http.request.uri.path, "/api/")`.

- **Destination port → Rewrite to** can send the request to 8443 on all plans. Valid destination ports range from 1 to 65535. Ensure the listener speaks the protocol selected by SSL/TLS. The public URL stays unchanged.

- Enterprise **DNS record** override (Resolve Override) chooses the hostname to resolve in your Cloudflare account. For external targets use a controlled CNAME to the upstream.

![Resolve Override → backend.example.com → IP :8443 / Host override → app.example.com → SNI + HTTP Host](./assets/diagram.svg)

- **Host header** selects the HTTP virtual host. Changing Host also changes TLS SNI unless an explicit **SNI** override is supplied. Both controls require Enterprise. The SNI override must belong to the same account.

- Check the certificate against the resulting TLS name and the origin log against Host and port. A correct IP alone can still reach the default virtual host.
