---
name: cloudflare-cname-flattening
title: "Apex CNAME flattening and verification"
description: "Predict when an alias returns IP addresses and when clients can see the CNAME."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["CNAME", "Apex", "Flattening"]
sources:
  - title: "Cloudflare Docs · Setup"
    url: "https://developers.cloudflare.com/dns/cname-flattening/set-up-cname-flattening/"
  - title: "Cloudflare Docs · Proxy status"
    url: "https://developers.cloudflare.com/dns/proxy-status/"
---

# Apex CNAME flattening and verification

**Zone → DNS → Settings → CNAME Flattening**

Predict when an alias returns IP addresses and when clients can see the CNAME.

- In **Records**, add CNAME `@` to the provider’s target. Cloudflare resolves the chain and synthesizes addresses so apex NS and SOA can coexist.

- Apex flattening is automatic on all plans. Proxied aliases also return edge addresses. Switching the apex to DNS only still leaves it flattened.

- On paid plans, compare **CNAME flattening for all CNAME records** with per-record **Flatten** under **Records → Edit**. Zone-wide flattening can hide verification aliases.

![@ · CNAME → Resolve chain → A / AAAA / _verify → DNS only · external → Visible CNAME](./assets/diagram.svg)

- For a provider explicitly querying CNAME, use a DNS-only subdomain and leave optional flattening off. Same-zone targets are flattened regardless of the setting.

- If no usable addresses return, check the final A/AAAA target and any circular references. A saved alias alone cannot supply a missing address.
