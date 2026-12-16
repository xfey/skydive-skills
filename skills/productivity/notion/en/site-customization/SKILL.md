---
name: notion-site-customization
title: "Site headers, navigation and custom domains"
description: "Site customization controls the public header. Domain mapping connects a hostname you already own."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Header", "Navigation", "Custom domain"]
sources:
  - title: "Publish a Notion Site"
    url: "https://www.notion.com/help/public-pages-and-web-publishing"
  - title: "Edit & customize your Notion Sites"
    url: "https://www.notion.com/help/edit-and-customize-your-notion-sites"
  - title: "Connect a custom domain with Notion Sites"
    url: "https://www.notion.com/help/connect-a-custom-domain-with-notion-sites"
---

# Site headers, navigation and custom domains

Site customization controls the public header. Domain mapping connects a hostname you already own.

1. On a paid plan open `Share → Publish → Site customization`. Choose `Theme` and set `Favicon` from the page icon or an upload.

2. In `Header` toggle `Breadcrumbs` and `Search`. Use `Navigation → Add page` to choose links, arrange them and select `Publish changes`.

3. Workspace owners can add a separately billed domain via `Settings → Sites → Domains → New domain → Custom domain`. Each domain needs its own add-on.

![Header — Search + breadcrumbs · Navigation — Page links · Custom domain — CNAME + TXT](./assets/diagram.svg)

4. Enter the hostname including its subdomain. At the DNS provider point its CNAME to `external.notion.site.` and copy the TXT name and unique value shown by Notion.

5. Return to `Verify` after DNS propagation. Choose the connected domain in the site’s publishing settings. Header navigation and domain mapping are independent.
