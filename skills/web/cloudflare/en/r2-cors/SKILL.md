---
name: cloudflare-r2-cors
title: "R2 CORS policies and browser preflight"
description: "Match a browser origin, request method and headers without changing object permissions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["R2", "CORS", "Preflight"]
sources:
  - title: "Cloudflare Docs · Configure CORS"
    url: "https://developers.cloudflare.com/r2/buckets/cors/"
  - title: "Cloudflare Docs · Public buckets"
    url: "https://developers.cloudflare.com/r2/buckets/public-buckets/"
---

# R2 CORS policies and browser preflight

**R2 object storage → Bucket → Settings → CORS Policy → Add CORS policy**

Match a browser origin, request method and headers without changing object permissions.

- In **JSON** supply an array of rules. A read-only example is `[{"AllowedOrigins":["https://app.example.com"],"AllowedMethods":["GET","HEAD"]}]`.

- Use the requesting page’s scheme, hostname and optional port in **AllowedOrigins**. Omit paths and the trailing slash. The bucket endpoint is the destination.

- For a presigned upload include `PUT` and list actual **AllowedHeaders** such as `Content-Type`. **ExposeHeaders** can make `ETag` readable to scripts.

![OPTIONS → Origin + method → Preflight result / Signed PUT → R2 authorization → ETag exposed](./assets/diagram.svg)

- Save and inspect the browser’s OPTIONS preflight and actual response. Compare Origin with Access-Control-Allow-Origin. **MaxAgeSeconds** caches preflight decisions.

- Purge stale cached responses on a custom domain after policy changes. CORS grants browser read access only when the underlying request is already authorized.
