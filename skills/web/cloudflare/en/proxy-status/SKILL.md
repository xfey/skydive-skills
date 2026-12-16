---
name: cloudflare-proxy-status
title: "Orange cloud and DNS-only routing"
description: "Select the web proxy or direct resolution for each hostname and verification method."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Proxied", "DNS only", "Orange cloud"]
sources:
  - title: "Cloudflare Docs · Proxy status"
    url: "https://developers.cloudflare.com/dns/proxy-status/"
  - title: "Cloudflare Docs · Time to Live (TTL)"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/"
---

# Orange cloud and DNS-only routing

**Zone → DNS → Records → Edit → Proxy status**

Select the web proxy or direct resolution for each hostname and verification method.

- For **A**, **AAAA** and **CNAME**, orange **Proxied** returns Cloudflare addresses. Supported HTTP(S) ports pass through edge TLS, WAF, rules and cache.

- Grey **DNS only** exposes the underlying answer. Use it for ordinary SSH, FTP, SMTP, IMAP and POP hosts. Point MX to a DNS-only mail host.

- When GitHub Pages or another provider needs the original DNS answer for initial verification, start grey. For ACME DNS-01 publish TXT or a visible delegated CNAME.

![Orange · HTTPS → Cloudflare WAF → Web origin / Grey · SMTP → DNS answer → Mail server](./assets/diagram.svg)

- HTTP-01 can work through the proxy if `/.well-known/acme-challenge/` reaches the validator unchanged. Check redirects and challenges before changing proxy status.

- One proxied A/AAAA makes all A/AAAA at that name proxied. Follow CNAME chains too. A grey sibling pointing at the same IP can reveal the origin.
