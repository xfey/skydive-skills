---
name: cloudflare-zone-files
title: "BIND zone file import and export"
description: "Preserve absolute targets and Cloudflare proxy attributes across a bulk DNS edit."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["BIND", "Zone file", "DNS"]
sources:
  - title: "Cloudflare Docs · Import and export records"
    url: "https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/"
---

# BIND zone file import and export

**Zone → DNS → Records → Import and Export**

Preserve absolute targets and Cloudflare proxy attributes across a bulk DNS edit.

- Select **Export** for a baseline. The BIND text describes DNS records. Save rules, certificates and account settings separately.

- Under `$ORIGIN example.com.`, the row `www 300 IN CNAME app.example.net.` makes the owner relative and the target absolute.

- Keep the terminal dot on external CNAME, MX, NS and SRV targets. Quote TXT content. Split files above 256 KiB, retaining the applicable origin in each part.

![cf-proxied:false → Overrides import → DNS only / Untagged A → Proxy box on → Proxied](./assets/diagram.svg)

- Choose the file under **Import DNS records**. **Proxy imported DNS records** supplies a default. An explicit `cf-proxied:false` or `true` in `cf_tags` takes precedence.

- Compare imported owners with existing rows, especially competing aliases and duplicate MX priorities. Review mail and verification hosts before delegating.
