---
name: cloudflare-ip-access
title: "IP Access Rules and account scope"
description: "Apply an address or ASN action to one site or all sites in an account."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["IP Access Rules", "ASN", "Allow"]
sources:
  - title: "Cloudflare Docs · Create an IP access rule"
    url: "https://developers.cloudflare.com/waf/tools/ip-access-rules/create/"
  - title: "Cloudflare Docs · IP Access rules actions"
    url: "https://developers.cloudflare.com/waf/tools/ip-access-rules/actions/"
---

# IP Access Rules and account scope

**Zone → Security → Security rules → Create rule → IP access rules**

Apply an address or ASN action to one site or all sites in an account.

- Enter an IPv4 or IPv6 address, supported CIDR range, ASN such as `AS64500`, or a country where the plan allows that action.

- Choose **Block** for a denial or **Managed Challenge** for browser verification. Use a WAF custom rule when host, path or method must also match.

- **Allow** for an IP or ASN can bypass custom rules, rate limiting and managed checks. A country Allow still leaves managed WAF rules in effect.

![192.0.2.8 → This website → One zone / AS64500 → Account scope → All zones](./assets/diagram.svg)

- Choose **This website** or **All websites in account** deliberately. Add a note identifying the intended range and reason, then select **Create**.

- Filter existing IP access rules by address and review account entries before adding a second one. Allowed traffic can be absent from Security Events.
