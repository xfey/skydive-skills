---
name: cloudflare-images
title: "Polish and URL image transformations"
description: "Choose transparent optimization or explicit resizing, cropping and format variants."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Polish", "Mirage", "Image Transformations"]
sources:
  - title: "Cloudflare Docs · Configure Polish"
    url: "https://developers.cloudflare.com/images/polish/configure-polish/"
  - title: "Cloudflare Docs · Transform via URL"
    url: "https://developers.cloudflare.com/images/optimization/transformations/url/"
  - title: "Cloudflare Docs · Cloudflare Mirage (deprecated)"
    url: "https://developers.cloudflare.com/speed/optimization/images/mirage/"
---

# Polish and URL image transformations

**Zone → Speed → Settings → Image Optimization → Polish**

Choose transparent optimization or explicit resizing, cropping and format variants.

- On eligible plans **Lossless** strips unnecessary metadata without degrading pixels. **Lossy** can recompress JPEGs more aggressively. Enable **AVIF**, **WebP** or both for smaller variants where supported.

- Purge a sample image after changing Polish and inspect `Cf-Polished` and `Content-Type` on a subsequent cached request. A larger conversion may be skipped.

- For explicit dimensions open **Account → Images → Transformations**, select the zone, enable Transformations and restrict allowed origins in **Sources**.

![/photo.jpg → Polish → Same dimensions / /cdn-cgi/image/ → width=640 → ≤ 640 px](./assets/diagram.svg)

- Request `/cdn-cgi/image/width=640,fit=scale-down,format=auto/photo.jpg` on that zone. Scale-down avoids enlargement. Crop variants need both target dimensions and a suitable fit.

- Limit distinct widths to control variant costs. Polish does not stack on transformed variants. **Mirage** was retired on September 15, 2025.
