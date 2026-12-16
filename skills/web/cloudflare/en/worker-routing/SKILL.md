---
name: cloudflare-worker-routing
title: "Worker Routes versus Custom Domains"
description: "Intercept selected paths on an existing origin or make a Worker the origin."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Workers", "Routes", "Custom Domains"]
sources:
  - title: "Cloudflare Docs · Routes"
    url: "https://developers.cloudflare.com/workers/configuration/routing/routes/"
  - title: "Cloudflare Docs · Custom Domains"
    url: "https://developers.cloudflare.com/workers/configuration/routing/custom-domains/"
---

# Worker Routes versus Custom Domains

**Workers & Pages → Worker → Settings → Domains & Routes → Add**

Intercept selected paths on an existing origin or make a Worker the origin.

- Choose **Route** for a proxied zone with an existing DNS record. Select the zone and enter a pattern such as `example.com/api/*` to intercept only matching requests.

- Omitting a scheme covers HTTP and HTTPS. Paths are case-sensitive. The trailing star covers descendants and query strings. Add a separate match for bare `/api` if needed.

- The most specific matching route wins. Inspect overlapping patterns and failure behavior before relying on a route for access checks.

![example.com/api/* → Route → Worker → origin / api.example.com → Custom Domain → Worker as origin](./assets/diagram.svg)

- Choose **Custom Domain** for an exact hostname such as `api.example.com` served entirely by the Worker. Cloudflare provisions DNS and a certificate. Resolve existing CNAME conflicts first.

- A Custom Domain covers every path on that host. Check the separate `workers.dev` endpoint and disable it if it should not remain another public entry.
