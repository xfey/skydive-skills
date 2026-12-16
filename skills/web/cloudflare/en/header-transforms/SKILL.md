---
name: cloudflare-header-transforms
title: "Request and response header transforms"
description: "Set, remove or append headers on the correct side of the cache."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Transform Rules", "Request headers", "Response headers"]
sources:
  - title: "Cloudflare Docs · Create a request header transform rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/request-header-modification/create-dashboard/"
  - title: "Cloudflare Docs · Create a response header transform rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/transform/response-header-modification/create-dashboard/"
---

# Request and response header transforms

**Zone → Rules → Overview → Create rule → Request Header Transform Rule or Response Header Transform Rule**

Set, remove or append headers on the correct side of the cache.

- Scope the rule, e.g. `starts_with(http.request.uri.path, "/assets/")`. **Modify request header** affects what the origin receives when contacted.

- **Set static** writes a literal. **Set dynamic** evaluates an expression such as `ip.src.country` for `X-Visitor-Country`. **Remove** clears the named field.

- Use **Modify response header** for browser-facing headers such as `X-Content-Type-Options: nosniff`. **Set** replaces existing values. **Add** retains them, which matters for multiple Set-Cookie fields.

![Incoming request → Set X-Visitor-Country → Origin / Cached response → Set nosniff → Browser](./assets/diagram.svg)

- Protected headers have restrictions. Change the upstream Host via **Origin Rules**. Response Cache-Control changes occur after the edge cache decision.

- Deploy and inspect response fields in browser Network. For added request fields use origin logs, since browser tools show what left the browser.
