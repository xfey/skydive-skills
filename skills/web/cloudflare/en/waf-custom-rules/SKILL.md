---
name: cloudflare-waf-custom-rules
title: "WAF custom expressions and actions"
description: "Combine request signals and choose blocking, browser challenges or limited exceptions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["WAF", "Custom Rules", "Managed Challenge"]
sources:
  - title: "Cloudflare Docs · Create a custom rule in the dashboard"
    url: "https://developers.cloudflare.com/waf/custom-rules/create-dashboard/"
  - title: "Cloudflare Docs · Actions"
    url: "https://developers.cloudflare.com/ruleset-engine/rules-language/actions/"
  - title: "Cloudflare Docs · Available skip options"
    url: "https://developers.cloudflare.com/waf/custom-rules/skip/options/"
---

# WAF custom expressions and actions

**Zone → Security → Security rules → Create rule → Custom rules**

Combine request signals and choose blocking, browser challenges or limited exceptions.

- In older navigation open **Security → WAF → Custom rules**. Select **Edit expression**. For a specific endpoint use `http.host eq "example.com" and http.request.uri.path eq "/login"`.

- Match a network with `ip.src in {192.0.2.0/24}`, country with `ip.src.country eq "DE"` or AS number with `ip.src.asnum eq 64500`. Group alternatives before adding a path restriction.

- `lower(http.user_agent) contains "crawler"` ignores case. User-Agent is self-reported. Combine it with other signals before choosing **Block**, which terminates the request.

![Filter matches → Block → Request ends / Filter matches → Scoped Skip → Other checks run](./assets/diagram.svg)

- **Managed Challenge** selects a check dynamically. **Interactive Challenge** requires interaction. **Non-Interactive Challenge** (JS Challenge) relies on browser execution. API clients may fail all three.

- **Skip** affects only selected remaining rules or products. Place it before the relevant check and retain logging. Deploy and inspect the rule ID under **Security → Analytics → Events**.
