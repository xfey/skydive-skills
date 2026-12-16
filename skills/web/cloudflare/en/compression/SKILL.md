---
name: cloudflare-compression
title: "Brotli and compression negotiation"
description: "Set response compression by content type and inspect the encoding actually negotiated."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Brotli", "Gzip", "Zstandard"]
sources:
  - title: "Cloudflare Docs · Create a compression rule in the dashboard"
    url: "https://developers.cloudflare.com/rules/compression-rules/create-dashboard/"
  - title: "Cloudflare Docs · Compression Rules settings"
    url: "https://developers.cloudflare.com/rules/compression-rules/settings/"
---

# Brotli and compression negotiation

**Zone → Rules → Overview → Create rule → Compression Rule**

Set response compression by content type and inspect the encoding actually negotiated.

- Use a proxied hostname. Start with **Default content types** or choose a custom expression to narrow compression to particular responses.

- Under **Compression options** choose **Auto** to let Cloudflare order supported algorithms. **Default** applies its usual content-type policy.

- For custom preferences put **Brotli** ahead of **Gzip** when supported. Browsers advertise `br`, `gzip` or `zstd` in `Accept-Encoding`. An unsupported coding cannot be forced.

![br, gzip → Brotli first → Content-Encoding: br / gzip only → Gzip fallback → gzip](./assets/diagram.svg)

- Deploy and inspect **Network → Headers** for `Content-Encoding` on an HTTPS text resource. Compare transferred and decoded sizes. Tiny or already compressed files may show little benefit.

- Check origin `Cache-Control: no-transform` if changes do not apply. Transport compression works independently of source minification and cache freshness.
