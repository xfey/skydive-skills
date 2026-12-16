---
name: cloudflare-rule-order
title: "Rules phases and Page Rules migration"
description: "Split legacy Page Rules by action and predict which match can still execute."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rulesets", "Page Rules", "Execution order"]
sources:
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
  - title: "Cloudflare Docs · Page Rules migration guide"
    url: "https://developers.cloudflare.com/rules/reference/page-rules-migration/"
---

# Rules phases and Page Rules migration

**Zone → Rules → Overview → Create rule**

Split legacy Page Rules by action and predict which match can still execute.

- Map **Forwarding URL** to a Redirect Rule, **Cache Level** to a Cache Rule and per-path SSL or Rocket Loader to a Configuration Rule. Rebuild each URL pattern as a filter.

- Single Redirects run before URL normalization and URL rewrites. A matching redirect terminates processing. The browser starts a fresh request at the destination.

- Rewrites precede Configuration and Origin Rules. Later WAF custom rules, rate limiting and managed rules can inspect the rewritten path. Use `raw.http.request.uri.path` where supported for the original.

![Single Redirect → URL Rewrite → Config + Origin → WAF → Bulk Redirect → Headers + Cache](./assets/diagram.svg)

- Bulk Redirects follow those security phases. Request header transforms precede Cache Rules. Response header changes happen on the way out.

- Reordering affects a phase only. Within one phase filters see the same input. Later matching nonterminating writes to the same setting generally win. Check representative URLs in **Rules simulator** (formerly Trace) before retiring the old rule.
