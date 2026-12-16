---
name: cloudflare-rule-expressions
title: "Expression Builder, sets and grouped conditions"
description: "Combine hostname, path and request fields without broadening the match accidentally."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Rules language", "Expression Builder", "Filters"]
sources:
  - title: "Cloudflare Docs · Edit expressions in the dashboard"
    url: "https://developers.cloudflare.com/ruleset-engine/rules-language/expressions/edit-expressions/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# Expression Builder, sets and grouped conditions

**Zone → Rules → Overview → Create rule → Select a rule type**

Combine hostname, path and request fields without broadening the match accidentally.

- Pick a rule type first. Under **When incoming requests match**, choose **Field → Operator → Value**. Hostname equals `example.com` becomes `http.host eq "example.com"`.

- **Edit expression** accepts `http.host in {"example.com" "www.example.com"}`. Separate set entries with spaces. Quote strings but leave IPs and numbers bare.

- Use `starts_with(http.request.uri.path, "/docs/")` for a directory. The path excludes the query. Match the bare `/docs` separately if needed.

![a.example.com → HTTPS · ssl → Match / b.example.com → HTTP · not ssl → No match](./assets/diagram.svg)

- **and** binds tighter than **or**. Group alternatives before adding restrictions, e.g. `(http.host eq "a.example.com" or http.host eq "b.example.com") and ssl`.

- Review **Expression Preview** before deploying. Functions, nested groups and unlisted fields can prevent switching back to the builder. Keep the full expression in the editor.
