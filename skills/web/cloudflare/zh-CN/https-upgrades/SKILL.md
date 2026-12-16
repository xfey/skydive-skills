---
name: cloudflare-https-upgrades
title: "HTTPS 重定向与混合内容重写"
description: "区分访客跳转、资源地址改写与机会性传输加密。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["HTTPS", "重定向", "混合内容"]
sources:
  - title: "Cloudflare Docs · Automatic HTTPS Rewrites"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/automatic-https-rewrites/"
  - title: "Cloudflare Docs · Opportunistic Encryption"
    url: "https://developers.cloudflare.com/ssl/edge-certificates/additional-options/opportunistic-encryption/"
---

# HTTPS 重定向与混合内容重写

**域 → SSL/TLS → 边缘证书**

区分访客跳转、资源地址改写与机会性传输加密。

- 先检查各代理主机的 HTTPS 版本。“始终使用 HTTPS”对全区域的 HTTP 请求返回永久重定向。

- 如要保留例外，在“规则 → 概述”创建限定范围的重定向规则并关闭全局开关。避免源站又将请求转回 HTTP。

- “自动 HTTPS 重写”在响应中改写已知支持 HTTPS 的合格 HTTP 资源链接。页面自身地址可以保持不变。

![HTTP 页面 → 始终使用 HTTPS → 301 → HTTPS / HTTP 图片 → 可重写资源 → HTTPS 图片](./assets/diagram.svg)

- 从浏览器控制台查找残留的混合内容，尤其是动态拼接的 URL。在源文件修正链接或迁移至 HTTPS 主机。

- “机会性加密”向兼容浏览器提供加密通道，地址仍为 HTTP。它不提供 HTTPS 身份标识或 HSTS 策略。
