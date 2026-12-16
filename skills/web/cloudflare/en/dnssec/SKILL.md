---
name: cloudflare-dnssec
title: "DNSSEC signing and registrar DS records"
description: "Connect the signed zone to the parent and retire delegation data in the correct order."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["DNSSEC", "DS", "DNSKEY"]
sources:
  - title: "Cloudflare Docs · DNSSEC"
    url: "https://developers.cloudflare.com/dns/dnssec/"
  - title: "Cloudflare Docs · DNSSEC states"
    url: "https://developers.cloudflare.com/dns/dnssec/dnssec-states/"
---

# DNSSEC signing and registrar DS records

**Zone → DNS → Settings → DNSSEC → Enable DNSSEC**

Connect the signed zone to the parent and retire delegation data in the correct order.

- Once the assigned nameservers are authoritative, enable signing. Reopen **DS record** on the DNSSEC card to recover the published parameters.

- For an external registrar open its DNSSEC panel. Copy **Key Tag**, **Algorithm**, **Digest Type** and **Digest** into the corresponding fields without converting the digest.

- The DS belongs in the parent via the registrar. A DS in this zone delegates a signed child. Cloudflare Registrar manages the parent step automatically.

![Registrar DS → DNSKEY → Signed RRset / Remove DS → Wait DS TTL → Stop signing](./assets/diagram.svg)

- **Pending** can persist until the parent publishes the matching DS. If validating resolvers report `SERVFAIL`, compare the parent tag and digest with the card.

- Before disabling signing or changing provider, remove the parent DS first and wait out its TTL. Keep the old signing keys active through that interval.
