---
name: cloudflare-protocols
title: "HTTP/2、HTTP/3 与 103 Early Hints"
description: "协商访客协议，在最终响应到达前加载关键资源。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["HTTP/2", "HTTP/3", "QUIC", "Early Hints"]
sources:
  - title: "Cloudflare Docs · HTTP/3 (with QUIC)"
    url: "https://developers.cloudflare.com/speed/optimization/protocol/http3/"
  - title: "Cloudflare Docs · Early Hints"
    url: "https://developers.cloudflare.com/cache/advanced-configuration/early-hints/"
---

# HTTP/2、HTTP/3 与 103 Early Hints

**域 → 速度 → 设置 → 协议优化**

协商访客协议，在最终响应到达前加载关键资源。

- 检查基于 TCP 多路复用的 HTTP/2 与基于 UDP 的 HTTP/3（QUIC）。使用证书已生效的代理 HTTPS 主机。

- 在网络面板显示“协议”列。浏览器可能先用 `h2`，再通过 Alt-Svc 获知 `h3`。UDP 受限时客户端可能继续用 TCP。

- 访客协议与“HTTP/2 回源”独立。`h3` 只描述浏览器与 Cloudflare 的连接。

![TCP · TLS → HTTP/2 → h2 / UDP · QUIC → HTTP/3 → h3](./assets/diagram.svg)

- 打开“内容优化 → Early Hints”。为 HTML 文档提供源站响应头，例如 `Link: </main.css>; rel=preload; as=style`。

- 后续符合条件的访问可在临时 **103** 中复用已学习的预加载或预连接链接。查看后续导航中资源是否提前启动，以及最终 200。
