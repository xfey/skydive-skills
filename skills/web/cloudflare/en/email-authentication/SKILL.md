---
name: cloudflare-email-authentication
title: "SPF, DKIM and DMARC record checks"
description: "Use the email security wizard and DNS editor to align sending domains and authentication."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["SPF", "DKIM", "DMARC"]
sources:
  - title: "Cloudflare Docs · Security records"
    url: "https://developers.cloudflare.com/dmarc-management/security-records/"
  - title: "Cloudflare Docs · Set up email records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/"
---

# SPF, DKIM and DMARC record checks

**Zone → Email → DMARC Management → Email record overview → View records**

Use the email security wizard and DNS editor to align sending domains and authentication.

- Older dashboards link **Email Security Wizard** from **DNS → Records**. Review existing records before applying suggestions. Manual entries use **Add record**.

- Keep one SPF TXT per sending name. Merge authorized providers into one `v=spf1` policy before the final `~all` or `-all`. SPF limits DNS-querying terms to ten.

- Publish the provider’s DKIM public key TXT or DNS-only CNAME at `selector._domainkey`. Match its selector and keep the signing key at the sender.

![SPF pass → Aligned MAIL FROM → DMARC pass / DKIM pass → Aligned d= → DMARC pass](./assets/diagram.svg)

- At `_dmarc`, begin with TXT `v=DMARC1; p=none; rua=mailto:reports@example.com` using a real reporting address. Review aggregate sources before quarantine or reject.

- DMARC passes when either the SPF envelope domain or the DKIM signing domain authenticates and aligns with the visible From domain. MX controls incoming delivery separately.
