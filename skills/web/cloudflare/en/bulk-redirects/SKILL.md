---
name: cloudflare-bulk-redirects
title: "Bulk redirect lists and subpath matching"
description: "Activate account-level URL mappings and control how suffixes propagate."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Bulk Redirects", "CSV", "Subpath"]
sources:
  - title: "Cloudflare Docs · Create Bulk Redirects in the dashboard"
    url: "https://developers.cloudflare.com/rules/url-forwarding/bulk-redirects/create-dashboard/"
  - title: "Cloudflare Docs · URL redirect parameters"
    url: "https://developers.cloudflare.com/rules/url-forwarding/bulk-redirects/reference/parameters/"
---

# Bulk redirect lists and subpath matching

**Zone → Rules → Settings → Bulk Redirects**

Activate account-level URL mappings and control how suffixes propagate.

- Under **Bulk Redirect Lists** select **Create Bulk Redirect List**. Name it and choose manual rows or CSV upload for static mappings on proxied source hosts.

- A minimal row is `https://example.com/old,https://example.com/new,301`. Review source, target and status in the import preview. Avoid duplicate sources.

- **Subpath matching** extends a path to its children. With **Preserve path suffix**, mapping `/old/` to `/new/` sends `/old/a` to `/new/a`. Without it all children land at the target.

![/old/a → Keep suffix → /new/a / /old/a → Drop suffix → /new/](./assets/diagram.svg)

- **Include subdomains** expands hostname scope independently. **Preserve query string** passes incoming parameters. Inspect both per row.

- Choose **Continue to Redirect Rules**, select the list and **Save and Deploy**. A list alone is inactive. Earlier Single Redirects can terminate matching traffic first.
