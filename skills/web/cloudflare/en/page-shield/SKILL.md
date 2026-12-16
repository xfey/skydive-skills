---
name: cloudflare-page-shield
title: "Page Shield script inventory and CSP rules"
description: "Monitor browser-loaded resources and stage Content Security Policy enforcement."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Page Shield", "Client-side security", "CSP"]
sources:
  - title: "Cloudflare Docs · Get started with client-side security"
    url: "https://developers.cloudflare.com/client-side-security/get-started/"
  - title: "Cloudflare Docs · Create a content security rule in the dashboard"
    url: "https://developers.cloudflare.com/client-side-security/rules/create-dashboard/"
---

# Page Shield script inventory and CSP rules

**Zone → Security → Settings → Client-side abuse**

Monitor browser-loaded resources and stage Content Security Policy enforcement.

- Enable **Continuous script monitoring** under Client-side security, formerly **Page Shield**. Detection relies on browser reports from visited pages.

- Open **Security → Web assets → Client-side resources**. Review host, resource URL and last seen information for scripts and connections. Compare affected pages with the expected dependencies.

- In **Notifications → Add** choose **Client-side security** and an available alert type. Scope alerts to the relevant zone and set recipients.

![Visited page → Browser report → Script inventory → Report-only CSP → Review violations → Enforce policy](./assets/diagram.svg)

- Where available use **Security rules → Create → Content security rules**. Scope by hostname or path and set allowed script or connection sources. Choose **Log** to report violations before using **Allow** to enforce the source list.

- Review CSP violations for dynamic dependencies before enforcing. Multiple enforced CSP headers apply together, so a more permissive added policy cannot relax the origin’s restrictions.
