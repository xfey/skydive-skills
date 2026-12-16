---
name: cloudflare-protocols
title: "HTTP/2, HTTP/3 and 103 Early Hints"
description: "Negotiate visitor protocols and start loading critical assets before the final response."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["HTTP/2", "HTTP/3", "QUIC", "Early Hints"]
sources:
  - title: "Cloudflare Docs · HTTP/3 (with QUIC)"
    url: "https://developers.cloudflare.com/speed/optimization/protocol/http3/"
  - title: "Cloudflare Docs · Early Hints"
    url: "https://developers.cloudflare.com/cache/advanced-configuration/early-hints/"
---

# HTTP/2, HTTP/3 and 103 Early Hints

**Zone → Speed → Settings → Protocol Optimization**

Negotiate visitor protocols and start loading critical assets before the final response.

- Check **HTTP/2** for multiplexed streams over TCP and **HTTP/3 (with QUIC)** for streams over UDP. Use a proxied HTTPS host with an active certificate.

- In browser Network enable the **Protocol** column. A first request may use `h2` before the browser learns `h3` via Alt-Svc. UDP restrictions can keep clients on TCP.

- The visitor protocol and **HTTP/2 to Origin** are separate. An `h3` entry describes only the browser connection to Cloudflare.

![TCP · TLS → HTTP/2 → h2 / UDP · QUIC → HTTP/3 → h3](./assets/diagram.svg)

- Open **Content Optimization → Early Hints**. Supply an origin response header such as `Link: </main.css>; rel=preload; as=style` on the HTML document.

- Cloudflare can reuse learned preload or preconnect links in an interim **103** on subsequent eligible visits. Check later navigations for early resource starts and the final 200.
