---
name: cloudflare-pages-static-rules
title: "Pages static redirects and headers"
description: "Check which uploaded static files control redirects, internal rewrites and response headers."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Pages", "_redirects", "_headers"]
sources:
  - title: "Cloudflare Docs · Redirects"
    url: "https://developers.cloudflare.com/pages/configuration/redirects/"
  - title: "Cloudflare Docs · Headers"
    url: "https://developers.cloudflare.com/pages/configuration/headers/"
---

# Pages static redirects and headers

**Workers & Pages → Pages project → Deployments → Deployment details**

Check which uploaded static files control redirects, internal rewrites and response headers.

- In the linked repository’s web editor place extensionless `_redirects` and `_headers` in the directory copied to the published root, often `public/`. They ship with each build.

- In `_redirects`, one line `/old/* /new/:splat 301` preserves the remainder. List exact paths before wildcard rules. Use 302 for a temporary move.

- A same-site line `/help /guide.html 200` serves the target internally while retaining the visible path. Redirect processing precedes header rules.

![/old/a → _redirects · 301 → /new/a / /assets/a.js → _headers → nosniff](./assets/diagram.svg)

- In `_headers`, put `/assets/*` on its own line, then indent `X-Content-Type-Options: nosniff` on the next line. Use additional indented lines for more headers.

- Inspect the preview’s Network panel for Location and headers. Paths served by Pages Functions need handling in the function or exclusion from its routes.
