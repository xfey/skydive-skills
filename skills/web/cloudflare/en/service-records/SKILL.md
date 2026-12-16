---
name: cloudflare-service-records
title: "MX, TXT, SRV and CAA fields"
description: "Publish mail exchangers, verification strings, service ports and CA restrictions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["MX", "TXT", "SRV", "CAA"]
sources:
  - title: "Cloudflare Docs · DNS record types"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/"
  - title: "Cloudflare Docs · Set up email records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/"
---

# MX, TXT, SRV and CAA fields

**Zone → DNS → Records → Add record → Type**

Publish mail exchangers, verification strings, service ports and CA restrictions.

- **MX** at `@` points to a mail server hostname with its own DNS-only A/AAAA records. Lower **Priority** wins, e.g. 10 before 20. Avoid an alias as the exchange.

- **TXT** separates **Name** from **Content**. Paste the provider token intact at the specified owner, often `@` or `_acme-challenge`. Keep unrelated TXT values.

- For **SRV**, form `_sip._tcp.example.com` from service, protocol and domain. Set **Target** to the server name and **Port** to the listening port, e.g. 5060.

![MX 10 → mail.example.com → A / AAAA / _sip._tcp → SRV 10 3 5060 → sip.example.com](./assets/diagram.svg)

- SRV tries the lowest priority first. Within that group weights 3 and 1 give roughly 75% and 25% of selections. These record types have no orange cloud.

- **CAA** normally uses flags `0`. Use `issue` for an authorized CA and `issuewild` for wildcard policy. Include the CAs needed by edge and origin renewals.
