---
name: cloudflare-nameserver-cutover
title: "Add a site and move nameservers"
description: "Move authoritative DNS to Cloudflare while keeping mail and web records intact."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Nameservers", "DNS", "Onboarding"]
sources:
  - title: "Cloudflare Docs · Onboard a domain"
    url: "https://developers.cloudflare.com/fundamentals/manage-domains/add-site/"
  - title: "Cloudflare Docs · Set up a primary zone (Full setup)"
    url: "https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/"
---

# Add a site and move nameservers

**Account home → Domains → Onboard a domain**

Move authoritative DNS to Cloudflare while keeping mail and web records intact.

- Enter the registrable domain, e.g. `example.com`, even if only `www` serves traffic. Choose quick scan, manual entry or a zone file, then select a plan.

- Compare **DNS → Records** with the old zone. Scans miss names. Check MX, TXT, delegated NS, wildcards and service records. Keep mail hosts DNS only.

- For ordinary full setup, remove any old DS at the registrar and let its TTL expire before switching. A stale chain causes `SERVFAIL`.

![Before switch → Copy records → Old DS expires / Registrar → Replace NS → Active → DNSSEC](./assets/diagram.svg)

- Copy both assigned nameservers from **Overview**. Replace the old set at the registrar. Adding NS to the child zone leaves parent delegation unchanged.

- Use **Check nameservers now** if offered. Registrar updates can take up to 24 hours. Keep both zones answering consistently through propagation. After **Active** and expiry of old NS caches, enable DNSSEC with the new DS.
