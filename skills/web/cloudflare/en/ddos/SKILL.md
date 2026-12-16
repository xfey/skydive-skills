---
name: cloudflare-ddos
title: "Under Attack Mode and HTTP DDoS overrides"
description: "Distinguish temporary browser checks from automatic DDoS mitigation."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["DDoS", "Under Attack Mode", "Security Level"]
sources:
  - title: "Cloudflare Docs · Under Attack mode"
    url: "https://developers.cloudflare.com/fundamentals/reference/under-attack-mode/"
  - title: "Cloudflare Docs · Security Level"
    url: "https://developers.cloudflare.com/waf/tools/security-level/"
  - title: "Cloudflare Docs · Configure in the dashboard"
    url: "https://developers.cloudflare.com/ddos-protection/managed-rulesets/http/http-overrides/configure-dashboard/"
---

# Under Attack Mode and HTTP DDoS overrides

**Zone → Overview → Quick Actions → Under Attack Mode**

Distinguish temporary browser checks from automatic DDoS mitigation.

- Cloudflare applies automatic DDoS protection continuously. The old **Security Level** reports Always protected. Historic High/Medium/Low threat-score instructions are obsolete.

- Turn on **Under Attack Mode** during an active layer 7 incident requiring extra checks. Visitors can receive an interstitial before the site loads.

- For a narrower browser path use **Rules → Overview → Configuration Rule → I'm Under Attack**. Exclude API and webhook traffic that cannot render a challenge.

![HTTP DDoS → Managed detection → Automatic mitigation / Under Attack → Browser check → Site access](./assets/diagram.svg)

- For managed mitigation open **Security → Security rules → DDoS protection → HTTP DDoS attack protection → Create override**. Available sensitivity, action and scope depend on plan.

- Review actions under **Security → Analytics → Events** by service. Turn temporary challenges off after the surge subsides. Automatic protection continues.
