---
name: cloudflare-managed-waf
title: "Managed rulesets and narrow WAF exceptions"
description: "Deploy managed protection and adjust a confirmed false positive by rule ID."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Managed rules", "OWASP", "WAF"]
sources:
  - title: "Cloudflare Docs · Deploy a WAF managed ruleset in the dashboard"
    url: "https://developers.cloudflare.com/waf/managed-rules/deploy-zone-dashboard/"
  - title: "Cloudflare Docs · Add an exception in the dashboard"
    url: "https://developers.cloudflare.com/waf/managed-rules/waf-exceptions/define-dashboard/"
---

# Managed rulesets and narrow WAF exceptions

**Zone → Security → Settings → Web application exploits**

Deploy managed protection and adjust a confirmed false positive by rule ID.

- Enable an available managed ruleset. Cloudflare Managed Rules use individual detections. OWASP Core Ruleset combines anomaly scores and compares the total with a threshold.

- Go to **Security rules → Managed rules**, open the matching **Execute** deployment and **Edit scope** to limit hosts or paths. Review action overrides before saving.

- In **Analytics → Events**, expand a false positive. Record service, rule ID, path and method. For OWASP distinguish contributing detections from the final score rule.

![Matched endpoint → Exception · ID A → Rule B still runs / Other path → Execute ruleset → Rules A + B](./assets/diagram.svg)

- Under **Security rules → Create → Managed rules** choose an exception. Match the smallest host, path and method combination, then **Select ruleset → Select rules** and locate that ID.

- Place the exception before the affected Execute rule. A ruleset-wide action override affects every matching request. Recheck events on adjacent paths for unintended changes.
