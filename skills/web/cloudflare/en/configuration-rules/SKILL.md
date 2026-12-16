---
name: cloudflare-configuration-rules
title: "Per-path configuration overrides"
description: "Apply selected SSL, security and script settings only to matching requests."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Configuration Rules", "Rocket Loader", "SSL"]
sources:
  - title: "Cloudflare Docs · Configuration Rules settings"
    url: "https://developers.cloudflare.com/rules/configuration-rules/settings/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# Per-path configuration overrides

**Zone → Rules → Overview → Create rule → Configuration Rule**

Apply selected SSL, security and script settings only to matching requests.

- Choose **Custom filter expression** and delimit the path, e.g. `http.request.uri.path eq "/admin" or starts_with(http.request.uri.path, "/admin/")`. This excludes `/administrator`.

- Under **Then** add **Rocket Loader → Off** to avoid reordering scripts on matched pages. Leave unrelated settings unset so the zone defaults apply.

- For **SSL**, select an origin mode supported by that backend, preferably Full (strict). This phase cannot fix a failed visitor TLS handshake.

![/admin/edit → Path matches → Rocket Loader off / /administrator → Outside scope → Zone default](./assets/diagram.svg)

- Use **I'm Under Attack** for a temporary browser check on selected paths. **Browser Integrity Check** is independent. Avoid browser challenges on machine endpoints.

- Evaluate the path after URL Rewrite Rules. Put the more specific override last when two matching rules set the same value, then deploy.
