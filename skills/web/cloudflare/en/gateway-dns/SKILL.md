---
name: cloudflare-gateway-dns
title: "Gateway DNS filtering and resolver logs"
description: "Apply allow or block decisions to DNS queries routed through Gateway."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gateway", "DNS filtering", "Zero Trust"]
sources:
  - title: "Cloudflare Docs · DNS policies"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/dns-policies/"
  - title: "Cloudflare Docs · Resolver endpoints"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/resolver-endpoints/"
  - title: "Cloudflare Docs · DNS filtering"
    url: "https://developers.cloudflare.com/cloudflare-one/traffic-controls/get-started/dns/"
---

# Gateway DNS filtering and resolver logs

**Zero Trust → Traffic controls → Firewall policies → DNS → Add a policy**

Apply allow or block decisions to DNS queries routed through Gateway.

- Under **Traffic controls → Resolver endpoints** configure a DNS location and point the network resolver to its assigned endpoints, or use an enrolled Cloudflare One Client with Gateway DNS.

- Under **Traffic**, set **Selector**, **Operator** and **Value**, e.g. **Domain → in** with a domain list. Domain includes subdomains, Host matches a specific name.

- Choose **Block** for prohibited domains or categories. Use **Allow** for narrower exceptions and position them before overlapping broad blocks at the same evaluation stage.

![DNS lookup → Allow → Resolved address / DNS lookup → Block → Gateway DNS log](./assets/diagram.svg)

- Save and trigger a fresh lookup. Open **Zero Trust → Insights → Logs → DNS** to inspect the query, action and policy. Check traffic logging if entries are absent.

- Cached answers and a browser using an unrelated secure DNS resolver may hide policy effects. DNS policies cannot distinguish URL paths on the same host.
